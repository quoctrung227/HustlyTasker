"""One-shot guard for the synthetic three-frame Groq v2 acceptance window."""

import base64
import json
import math
import os
import time
from contextlib import contextmanager
from contextvars import ContextVar
from hashlib import sha256
from pathlib import Path
from threading import Lock
from unittest.mock import patch
from uuid import UUID

from ai_video_acceptance_guard import (
    CLIP_SHA256,
    GROQ_ENDPOINT,
    INPUT_CAP,
    MIN_SPACING_SECONDS,
    TEXT_MODEL,
    TEXT_RESERVE,
    VISION_MODEL,
    VISION_RESERVE,
    ControlledVideoGuard,
    _CAPTURE_LIMIT,
    _JPEG_PREFIX,
    _RUN_ID,
    _VISION_SCHEMA,
    _default_clock,
    _digest,
    _json,
    _provider_response_fields,
    _require,
    _safe_usage,
)

WINDOW_KIND = "groq-video-multiframe-live-v2"
FRAMES = {
    "F1": (0, "91a9cc6866614acafce01b17e1b17ab0953071735f47e48c3222463abebac2e9"),
    "F2": (3000, "b3c399383fd6d0b11cea0b2d977ec41b82a7a747c63a87787e4f5866339d1538"),
    "F3": (4800, "0ad69fa8ff1f8cc489bae42204c1b01e7dbbfe26f56c6696d013b8d59f2f6d9b"),
}
SLOTS = (*FRAMES, "text")
TOTAL_RESERVE = len(FRAMES) * VISION_RESERVE + TEXT_RESERVE
EXPECTED_MEDIA = {"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"}
LEDGER_FILENAME = "dispatch-guard.sqlite3"
FAKE_TRANSPORT_KEY = "synthetic-video-fake-only"
_transport_lock = Lock()

_LEDGER_SCHEMA = """
CREATE TABLE metadata (singleton INTEGER PRIMARY KEY CHECK(singleton = 1),
                       config TEXT NOT NULL, sealed_reason TEXT,
                       closed INTEGER NOT NULL DEFAULT 0 CHECK(closed IN (0, 1)),
                       synthesis_digest TEXT, dropped_digest TEXT);
CREATE TABLE attempts (
    number INTEGER PRIMARY KEY,
    slot TEXT NOT NULL UNIQUE,
    model TEXT NOT NULL,
    timestamp_ms INTEGER,
    reserved_tokens INTEGER NOT NULL,
    claimed_at REAL NOT NULL,
    claimed_uptime REAL NOT NULL,
    state TEXT NOT NULL CHECK(state IN ('claimed', 'validated', 'failed')),
    http_status INTEGER,
    latency_ms INTEGER,
    input_tokens INTEGER,
    output_tokens INTEGER,
    total_tokens INTEGER,
    cached_tokens INTEGER,
    reasoning_tokens INTEGER,
    error_code TEXT,
    finding_hashes TEXT,
    dispatch_id TEXT UNIQUE,
    CHECK((number BETWEEN 1 AND 3 AND slot = 'F' || number AND reserved_tokens = 4608)
          OR (number = 4 AND slot = 'text' AND reserved_tokens = 5120))
);
"""


def _wire_finding(finding):
    from apps.ai.provider_privacy import redact_provider_text

    return [finding["category"], finding["certainty"], "|".join(finding["frame_ids"]),
            redact_provider_text(finding["description"])]


def _frame_outcome(row, sources):
    if row["state"] == "claimed":
        return "pending"
    if row["state"] == "failed":
        return "content_error" if sources.get("recoverable_frame_content") else "terminal_error"
    if row["slot"] == "text":
        return "synthesis"
    return "no_evidence" if sources.get("no_evidence") else "observations"


def _checks(contract):
    from apps.ai.openai_adapter import LiveInput
    from apps.ai.providers import Feature
    from apps.ai.video_quality import VIDEO_PLAN_SCHEMA_NAME, video_plan_schema
    from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS

    _require(type(contract) is LiveInput and contract.feature == Feature.TASK_PLAN
             and contract.schema_name == VIDEO_PLAN_SCHEMA_NAME
             and contract.instructions == _SYNTHESIS_INSTRUCTIONS
             and type(contract.data) is dict and set(contract.data) == {
                 "frames", "media", "observations", "approved", "requirements", "count", "deadline",
             } and type(contract.data["count"]) is int and contract.data["count"] == 1,
             "SYNTHETIC_ADAPTER_INPUT")
    data = contract.data
    _require(type(data["frames"]) is dict and type(data["media"]) is dict
             and type(data["requirements"]) is str and type(data["observations"]) is list
             and len(data["observations"]) > 0 and type(data["approved"]) is list
             and all(type(item) is list and len(item) == 4 and all(type(value) is str for value in item)
                     for item in data["observations"])
             and all(type(item) is list and len(item) == 2 and all(type(value) is str for value in item)
                     for item in data["approved"]), "SYNTHETIC_SYNTHESIS_INPUT")
    schema = video_plan_schema(1, data)
    _require(_json(contract.schema) == _json(schema), "SYNTHETIC_ADAPTER_SCHEMA")
    return data, schema


class MultiframeVideoGuard(ControlledVideoGuard):
    """Bind the adapter's actual Groq POST to one reviewable, durable window."""

    def __init__(self, run_dir, *, run_id, mode, deadline, _clock=None):
        _require(type(run_id) is str and _RUN_ID.fullmatch(run_id), "WINDOW_ID")
        _require(mode in ("fake", "live"), "WINDOW_MODE")
        _require(deadline is None or type(deadline) is str and len(deadline) <= 35, "SYNTHETIC_DEADLINE")
        _require(_clock is None or mode == "fake", "LIVE_REQUIRES_REAL_CLOCK")
        self.path = Path(run_dir).absolute() / LEDGER_FILENAME
        self.run_id = run_id
        self.mode = mode
        self.deadline = deadline
        self.window_kind = WINDOW_KIND
        self.clock = _clock if _clock is not None else _default_clock
        self.config = _json({
            "window_kind": self.window_kind, "run": run_id, "mode": mode, "clip": CLIP_SHA256,
            "frames": FRAMES, "deadline": deadline,
        })

    @classmethod
    def create(cls, run_dir, **config):
        guard = cls(run_dir, **config)
        with os.fdopen(os.open(guard.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb"):
            pass
        with guard._connection() as conn:
            conn.executescript(_LEDGER_SCHEMA)
            conn.execute("INSERT INTO metadata (singleton, config) VALUES (1, ?)", (guard.config,))
        return guard

    def _metadata(self, conn):
        row = conn.execute("SELECT * FROM metadata WHERE singleton = 1").fetchone()
        _require(row is not None and row["config"] == self.config, "WINDOW_IDENTITY_CHANGED")
        return row

    def snapshot(self):
        with self._connection() as conn:
            conn.execute("BEGIN")
            metadata = self._metadata(conn)
            attempts = []
            for row in conn.execute("SELECT * FROM attempts ORDER BY number"):
                attempt = dict(row)
                sources = json.loads(attempt.pop("finding_hashes") or "{}")
                attempt.pop("claimed_uptime")
                attempt.update(outcome=_frame_outcome(row, sources), frame_warning=sources.get("frame_warning"),
                               usage_reconciled=bool(row["dispatch_id"]))
                attempts.append(attempt)
        return {
            "window_kind": self.window_kind, "run_id": self.run_id, "mode": self.mode,
            "sealed_reason": metadata["sealed_reason"], "synthesis_digest": metadata["synthesis_digest"],
            "closed": bool(metadata["closed"]),
            "attempts": attempts, "attempt_count": len(attempts),
            "reserved_tokens": sum(row["reserved_tokens"] for row in attempts),
        }

    def seal(self, reason="finished"):
        _require(reason in ("finished", "workflow_failed"), "SEAL_REASON")
        with self._write() as conn:
            self._metadata(conn)
            conn.execute("""UPDATE metadata SET closed=1, sealed_reason=COALESCE(sealed_reason, ?)
                         WHERE singleton=1""", (reason,))

    def record_accounted_frame(self, slot, dispatch):
        """Allow a next distinct slot only after Django settled the preceding send."""
        _require(type(slot) is str and slot in FRAMES and type(dispatch) is dict, "FRAME_SETTLEMENT_REQUIRED")
        dispatch_id = str(dispatch.get("id"))
        try:
            identity = UUID(dispatch_id)
        except ValueError:
            identity = None
        _require(identity is not None and identity.int != 0 and str(identity) == dispatch_id, "FRAME_DISPATCH_ID")
        with self._write() as conn:
            metadata = self._metadata(conn)
            _require(not metadata["closed"], "WINDOW_CLOSED")
            latest = conn.execute("SELECT * FROM attempts ORDER BY number DESC LIMIT 1").fetchone()
            _require(latest is not None and latest["slot"] == slot and latest["http_status"] == 200
                     and latest["dispatch_id"] is None and not conn.execute(
                         "SELECT 1 FROM attempts WHERE dispatch_id=?", (dispatch_id,)
                     ).fetchone(), "FRAME_SETTLEMENT_SCOPE")
            outcome = _frame_outcome(latest, json.loads(latest["finding_hashes"] or "{}"))
            recovered = outcome == "content_error"
            _require((recovered and metadata["sealed_reason"] == "provider_attempt_failed"
                      and latest["error_code"] == "INVALID_PROVIDER_RESPONSE")
                     or (outcome in ("observations", "no_evidence") and metadata["sealed_reason"] is None),
                     "TERMINAL_FRAME_OUTCOME")
            expected = {
                "feature": "video_analysis", "execution_mode": "GROQ_LIVE",
                "status": "RECONCILED" if recovered else "SUCCEEDED", "usage_status": "REPORTED",
                "provider": "groq", "model": VISION_MODEL, "error_code": latest["error_code"] or "",
                "billed_cost": None, "accounted_amount": 0, "input_token_limit": INPUT_CAP,
                "output_token_limit": VISION_RESERVE - INPUT_CAP,
            }
            _require(all(name in dispatch and dispatch[name] == value for name, value in expected.items()),
                     "UNACCOUNTED_FRAME_OUTCOME")
            inputs, outputs, total = (latest[name] for name in ("input_tokens", "output_tokens", "total_tokens"))
            _require(inputs is not None and 1 <= inputs <= INPUT_CAP
                     and outputs is not None and 1 <= outputs <= VISION_RESERVE - INPUT_CAP
                     and total == inputs + outputs and dispatch.get("input_tokens") == inputs
                     and dispatch.get("output_tokens") == outputs, "INVALID_RECONCILED_FRAME_USAGE")
            conn.execute("UPDATE attempts SET dispatch_id=? WHERE slot=?", (dispatch_id, slot))
            if recovered:
                conn.execute("UPDATE metadata SET sealed_reason=NULL WHERE singleton=1")

    def _reviewable_attempts(self, prior, sealed_reason):
        _require(sealed_reason is None and tuple(row["slot"] for row in prior) == tuple(FRAMES)
                 and all(row["dispatch_id"] is not None for row in prior), "THREE_SETTLED_FRAMES_REQUIRED")
        witnessed = [(row, json.loads(row["finding_hashes"])) for row in prior]
        usable = [(row, sources) for row, sources in witnessed if _frame_outcome(row, sources) == "observations"]
        _require(any(sources["observed"] for _, sources in usable), "DIRECT_OBSERVATION_REQUIRED")
        partial = len(usable) != len(FRAMES) or any(sources["frame_warning"] for _, sources in usable)
        return usable, partial

    def authorize_synthesis(self, contract, *, dropped=None, accept_partial=False):
        from apps.ai.provider_privacy import redact_provider_text

        data, schema = _checks(contract)
        _require(_json(data["media"]) == _json(EXPECTED_MEDIA) and data["deadline"] == self.deadline,
                 "SYNTHETIC_SYNTHESIS_INPUT")
        requirements = data["requirements"]
        _require(1 <= len(requirements) <= 1200 and bool(requirements.strip())
                 and requirements == redact_provider_text(requirements), "SYNTHETIC_REQUIREMENTS")
        observations, approved = data["observations"], data["approved"]
        _require(dropped is None or (
            type(dropped) is dict and set(dropped) == {"category", "certainty", "description", "frame_ids"}
            and type(dropped["description"]) is str and type(dropped["frame_ids"]) is list
            and len(dropped["frame_ids"]) == 1 and type(dropped["frame_ids"][0]) is str),
                 "DROPPED_OBSERVATION_SHAPE")
        observed_hashes = [_digest(item) for item in observations]
        approval_hashes = [_digest(item) for item in approved]
        dropped_hash = _digest(_wire_finding(dropped)) if dropped else None
        with self._write() as conn:
            metadata = self._metadata(conn)
            _require(not metadata["closed"], "WINDOW_CLOSED")
            _require(metadata["synthesis_digest"] is None, "SYNTHESIS_REVIEW_CLOSED")
            prior = conn.execute("SELECT * FROM attempts ORDER BY number").fetchall()
            usable, partial = self._reviewable_attempts(prior, metadata["sealed_reason"])
            retained = {digest for _, source in usable for digest in source["observed"]}
            suggestions = {key: value for _, source in usable for key, value in source["suggestions"].items()}
            source_hashes = {digest for _, source in usable for digest in source["known"]}
            _require((dropped_hash is None or dropped_hash in source_hashes) and len(set(observed_hashes)) == len(observed_hashes)
                     and set(observed_hashes) <= retained and dropped_hash not in observed_hashes
                     and len(set(approval_hashes)) == len(approval_hashes)
                     and all(key in suggestions and dropped_hash != suggestions[key] for key in approval_hashes),
                     "REVIEWED_SYNTHESIS_PROVENANCE")
            cited = {ref for item in observations for ref in item[2].split("|")}
            cited.update(ref for item in approved for ref in item[0].split("|"))
            frame_map = {row["slot"]: row["timestamp_ms"] for row, _ in usable if row["slot"] in cited}
            _require(accept_partial is partial and _json(data["frames"]) == _json(frame_map), "REVIEWED_FRAME_COVERAGE")
            conn.execute("UPDATE metadata SET synthesis_digest=?, dropped_digest=? WHERE singleton=1",
                         (_digest([data, schema]), dropped_hash))

    def _wire(self, url, body, timeout, request):
        from apps.ai.groq_adapter import _wire_schema
        from apps.ai.openai_adapter import _decode, _json as provider_json
        from apps.ai.video_quality import VIDEO_PLAN_SCHEMA_NAME
        from apps.ai.video_vision import _INSTRUCTIONS, _schema as vision_schema, VisionInput

        _require(url == GROQ_ENDPOINT, "ENDPOINT")
        _require(type(body) is bytes and len(body) <= 720_000, "WIRE_SIZE")
        _require(type(timeout) in (int, float) and 0 < timeout <= 120, "DEADLINE")
        if type(request) is VisionInput:
            slot, timestamp = request.frame_id, request.timestamp_ms
            _require((timestamp, sha256(request.jpeg_bytes).hexdigest()) == FRAMES.get(slot), "FRAME_IDENTITY")
            image = base64.b64encode(request.jpeg_bytes).decode("ascii")
            _require(len(body) - len(image) + 512 + 2048 <= INPUT_CAP, "VISION_INPUT_CAP")
            content = [
                {"type": "text", "text": provider_json({"frame_id": slot, "timestamp_ms": timestamp})},
                {"type": "image_url", "image_url": {"url": _JPEG_PREFIX + image}},
            ]
            model, schema_name, schema = VISION_MODEL, _VISION_SCHEMA, vision_schema(slot, timestamp)
            instructions, reserved, synthesis_digest = _INSTRUCTIONS, VISION_RESERVE, None
            options = {"max_completion_tokens": 512, "reasoning_effort": "none"}
        else:
            slot, timestamp, reserved = "text", None, TEXT_RESERVE
            _require(len(body) + 1024 <= INPUT_CAP, "TEXT_INPUT_CAP")
            data, schema = _checks(request)
            content = provider_json(data)
            model, schema_name = TEXT_MODEL, VIDEO_PLAN_SCHEMA_NAME
            instructions = request.instructions
            synthesis_digest = _digest([data, schema])
            options = {"max_completion_tokens": 1024, "reasoning_effort": "low", "include_reasoning": False}
        expected = {
            "model": model, "messages": [{"role": "system", "content": instructions}, {"role": "user", "content": content}],
            "response_format": {"type": "json_schema", "json_schema": {
                "name": schema_name, "strict": True, "schema": _wire_schema(schema),
            }},
            "stream": False, **options,
        }
        _require(_json(_decode(body, 720_000)) == _json(expected), "WIRE_CONTRACT")
        return slot, model, timestamp, reserved, synthesis_digest

    def _claim(self, request):
        slot, model, timestamp, reserved, synthesis_digest = request
        with self._write() as conn:
            metadata = self._metadata(conn)
            _require(not metadata["closed"], "WINDOW_CLOSED")
            prior = conn.execute("SELECT * FROM attempts ORDER BY number").fetchall()
            _require(len(prior) < len(SLOTS) and sum(row["reserved_tokens"] for row in prior) + reserved <= TOTAL_RESERVE,
                     "WINDOW_BUDGET")
            if slot == "text":
                self._reviewable_attempts(prior, metadata["sealed_reason"])
                _require(metadata["synthesis_digest"] is not None and synthesis_digest == metadata["synthesis_digest"],
                         "REVIEWED_SYNTHESIS_CHANGED")
            else:
                _require(metadata["sealed_reason"] is None
                         and all(row["dispatch_id"] is not None for row in prior), "PRIOR_FRAME_NOT_SETTLED")
                _require(slot == SLOTS[len(prior)], "FRAME_SEQUENCE")
            now, uptime = self.clock()
            _require(math.isfinite(now) and math.isfinite(uptime), "CLOCK")
            if prior:
                _require(now - prior[-1]["claimed_at"] >= MIN_SPACING_SECONDS
                         and uptime - prior[-1]["claimed_uptime"] >= MIN_SPACING_SECONDS, "QUOTA_WINDOW")
            conn.execute("""INSERT INTO attempts
                         (number, slot, model, timestamp_ms, reserved_tokens, claimed_at, claimed_uptime, state)
                         VALUES (?, ?, ?, ?, ?, ?, ?, 'claimed')""",
                         (len(prior) + 1, slot, model, timestamp, reserved, now, uptime))
        return slot

    def _record_response(self, receipt, ticket, request, response, key):
        from apps.ai.errors import AIError
        from apps.ai.openai_adapter import _decode

        slot, model, timestamp, reserved, _ = request
        body = getattr(response, "body", None)
        evidence = {"window_kind": self.window_kind, "run_id": self.run_id, "mode": self.mode, "slot": slot,
                    "expected_model": model, "timestamp_ms": timestamp, "reserved_tokens": reserved,
                    "http_status": ticket["status"], "latency_ms": ticket["latency"], "capture_status": "body_unavailable"}
        if type(body) is bytes and body:
            evidence.update(body_bytes=len(body), body_sha256=sha256(body).hexdigest())
            try:
                envelope = _decode(body, _CAPTURE_LIMIT)
            except AIError:
                evidence["capture_status"] = "invalid_or_oversize_envelope"
            else:
                evidence["capture_status"] = "captured"
                evidence["response"] = _provider_response_fields(envelope, key)
                ticket["usage"] = _safe_usage(envelope)
        encoded = json.dumps(evidence, ensure_ascii=True, allow_nan=False, indent=2) + "\n"
        with os.fdopen(os.open(receipt, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())

    @contextmanager
    def guarded_transport(self, *, fake_post=None):
        from apps.ai.errors import AIError
        from apps.ai.groq_adapter import GroqChatCompletionsAdapter, GroqHttpsTransport, GroqInvalidFrameObservations
        from apps.ai.live_runtime import OpenAIHttpsTransport
        from apps.ai.openai_adapter import LiveInput
        from apps.ai.video_quality import is_observed, is_suggestion, parse_video_plan, review_observation
        from apps.ai.video_vision import VisionInput

        _require((self.mode == "fake" and callable(fake_post)) or (self.mode == "live" and fake_post is None),
                 "TRANSPORT_MODE")
        _require(self.mode != "fake" or not any(os.environ.get(name) for name in ("GROQ_API_KEY", "OPENAI_API_KEY")),
                 "REHEARSAL_CREDENTIALS")
        active = ContextVar("multiframe_video_attempt", default=None)

        def reject_openai(*args, **kwargs):
            _require(False, "PROVIDER_NOT_AUTHORIZED")

        def post(transport, *, url, body, timeout_seconds, max_response_bytes, control):
            ticket = active.get()
            _require(ticket is not None and ticket["slot"] is None, "NO_AUTHORIZED_ADAPTER_CALL")
            _require(type(max_response_bytes) is int and 0 < max_response_bytes <= _CAPTURE_LIMIT, "RESPONSE_LIMIT")
            request = self._wire(url, body, timeout_seconds, ticket["request"])
            receipt = self.path.with_name(f"provider-response-{request[0]}.json")
            _require(not receipt.exists() and not receipt.is_symlink(), "RESPONSE_RECEIPT_EXISTS")
            control.check()
            ticket["slot"] = self._claim(request)
            start = time.perf_counter()
            response = None
            try:
                response = actual_post(transport, url=url, body=body, timeout_seconds=timeout_seconds,
                                       max_response_bytes=max_response_bytes, control=control)
            finally:
                ticket["latency"] = round((time.perf_counter() - start) * 1000)
                status = getattr(response, "status_code", None)
                if type(status) is int and 100 <= status <= 599:
                    ticket["status"] = status
                self._record_response(receipt, ticket, request, response, transport._key)
            return response

        def generate(adapter, request, control):
            _require(active.get() is None, "NESTED_ADAPTER_CALL")
            _require(type(adapter._transport) is GroqHttpsTransport, "TRANSPORT_NOT_AUTHORIZED")
            _require(self.mode != "fake" or adapter._transport._key == FAKE_TRANSPORT_KEY, "REHEARSAL_CREDENTIALS")
            _require(type(request) in (VisionInput, LiveInput), "SYNTHETIC_ADAPTER_INPUT")
            ticket = {"slot": None, "status": None, "latency": None, "usage": (None,) * 5, "request": request}
            token = active.set(ticket)
            try:
                result = actual_generate(adapter, request, control)
                _require(ticket["slot"] is not None, "UNTRACKED_ADAPTER_RESULT")
                sources = None
                if type(request) is VisionInput:
                    finding = request.validate(result.raw_json)
                    sources = {
                        "known": [], "observed": [], "suggestions": {},
                        "no_evidence": not finding["observations"],
                        "frame_warning": ("INVALID_OBSERVATION_DESCRIPTION"
                                          if finding.get("discarded_blank_description") else None),
                    }
                    for item in finding["observations"]:
                        reviewed = review_observation({**item, "frame_ids": [finding["frame_id"]]})
                        wire = _wire_finding(reviewed)
                        digest = _digest(wire)
                        sources["known"].append(digest)
                        if is_observed(reviewed):
                            sources["observed"].append(digest)
                        if is_suggestion(reviewed):
                            sources["suggestions"][_digest(wire[2:])] = digest
                else:
                    parse_video_plan(result.raw_json, count=1, deadline=self.deadline, data=request.data)
            except BaseException as error:
                if ticket["slot"] is not None:
                    code = error.code.value if isinstance(error, AIError) else "OUTCOME_UNKNOWN"
                    recovery = ({"recoverable_frame_content": True}
                                if type(request) is VisionInput and isinstance(error, GroqInvalidFrameObservations) else None)
                    self._complete(ticket, finding_hashes=recovery, error_code=code)
                raise
            else:
                self._complete(ticket, finding_hashes=sources)
                return result
            finally:
                active.reset(token)

        _require(_transport_lock.acquire(blocking=False), "ACTIVE_TRANSPORT_GUARD")
        try:
            actual_post = GroqHttpsTransport.post if fake_post is None else fake_post
            actual_generate = GroqChatCompletionsAdapter.generate
            with (patch.object(GroqHttpsTransport, "post", post),
                  patch.object(GroqChatCompletionsAdapter, "generate", generate),
                  patch.object(OpenAIHttpsTransport, "post", reject_openai)):
                yield
        finally:
            _transport_lock.release()
