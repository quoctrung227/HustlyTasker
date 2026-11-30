"""One-shot guard for the final synthetic three-frame Groq acceptance window."""

import base64
import json
import math
import os
import time
from contextlib import contextmanager
from contextvars import ContextVar
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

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
    _TEXT_SCHEMA,
    _VISION_SCHEMA,
    _default_clock,
    _digest,
    _json,
    _provider_response_fields,
    _require,
    _safe_usage,
)

WINDOW_KIND = "groq-video-multiframe-live-v1"
RETEST_WINDOW_KIND = "groq-video-partial-retest-v1"
CONTINUATION_WINDOW_KIND = "groq-video-frame-retest-v1"
FRAMES = {
    "F1": (0, "91a9cc6866614acafce01b17e1b17ab0953071735f47e48c3222463abebac2e9"),
    "F2": (3000, "b3c399383fd6d0b11cea0b2d977ec41b82a7a747c63a87787e4f5866339d1538"),
    "F3": (4800, "0ad69fa8ff1f8cc489bae42204c1b01e7dbbfe26f56c6696d013b8d59f2f6d9b"),
}
SLOTS = (*FRAMES, "text")
TOTAL_RESERVE = len(FRAMES) * VISION_RESERVE + TEXT_RESERVE
EXPECTED_MEDIA = {"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"}
LEDGER_FILENAME = "dispatch-guard.sqlite3"

_LEDGER_SCHEMA = """
CREATE TABLE metadata (singleton INTEGER PRIMARY KEY CHECK(singleton = 1),
                       config TEXT NOT NULL, sealed_reason TEXT,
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
    content_reconciled INTEGER NOT NULL DEFAULT 0 CHECK(content_reconciled IN (0, 1)),
    CHECK((number BETWEEN 1 AND 3 AND slot = 'F' || number AND reserved_tokens = 4608)
          OR (number IN (3, 4) AND slot = 'text' AND reserved_tokens = 5120))
);
"""


def _wire_finding(finding):
    from apps.ai.provider_privacy import redact_provider_text

    return [finding["category"], finding["certainty"], "|".join(finding["frame_ids"]),
            redact_provider_text(finding["description"])]


class MultiframeVideoGuard(ControlledVideoGuard):
    """Bind the adapter's actual Groq POST to one reviewable, durable window."""

    def __init__(self, run_dir, *, run_id, mode, deadline, partial_window=False, continuation_window=False, _clock=None):
        _require(type(run_id) is str and _RUN_ID.fullmatch(run_id), "WINDOW_ID")
        _require(mode in ("fake", "live"), "WINDOW_MODE")
        _require(deadline is None or type(deadline) is str and len(deadline) <= 35, "SYNTHETIC_DEADLINE")
        _require(_clock is None or mode == "fake", "LIVE_REQUIRES_REAL_CLOCK")
        _require(not (partial_window and continuation_window), "EXCLUSIVE_WINDOW_KIND")
        self.path = Path(run_dir).absolute() / LEDGER_FILENAME
        self.run_id = run_id
        self.mode = mode
        self.deadline = deadline
        self.partial_window = partial_window or continuation_window
        self.continuation_window = continuation_window
        self.window_kind = (CONTINUATION_WINDOW_KIND if continuation_window else
                            RETEST_WINDOW_KIND if partial_window else WINDOW_KIND)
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
        return {**super().snapshot(), "window_kind": self.window_kind}

    def seal(self, reason="finished"):
        if not self.partial_window:
            return super().seal(reason)
        _require(reason in ("finished", "workflow_failed"), "SEAL_REASON")
        with self._write() as conn:
            self._metadata(conn)
            conn.execute("""UPDATE metadata SET sealed_reason=? WHERE singleton=1
                         AND (sealed_reason IS NULL OR sealed_reason='provider_attempt_failed')""", (reason,))

    def record_accounted_content_failure(self, slot, dispatch):
        """Open the next distinct slot only after Django settled a known frame error."""
        _require(self.continuation_window and slot in FRAMES, "CONTINUATION_WINDOW_REQUIRED")
        with self._write() as conn:
            metadata = self._metadata(conn)
            latest = conn.execute("SELECT * FROM attempts ORDER BY number DESC LIMIT 1").fetchone()
            _require(metadata["sealed_reason"] == "provider_attempt_failed" and latest is not None
                     and latest["slot"] == slot and latest["state"] == "failed" and latest["http_status"] == 200
                     and latest["finding_hashes"] == _json({"recoverable_frame_content": True})
                     and latest["error_code"] == "INVALID_PROVIDER_RESPONSE"
                     and dispatch is not None and dispatch["feature"] == "video_analysis"
                     and dispatch["status"] == "RECONCILED" and dispatch["usage_status"] == "REPORTED"
                     and dispatch["provider"] == "groq" and dispatch["model"] == VISION_MODEL
                     and dispatch["error_code"] == latest["error_code"] and dispatch["billed_cost"] is None
                     and dispatch["accounted_amount"] == 0 and dispatch["input_token_limit"] == INPUT_CAP
                     and dispatch["output_token_limit"] == VISION_RESERVE - INPUT_CAP, "UNACCOUNTED_FRAME_FAILURE")
            inputs, outputs, total = (latest[name] for name in ("input_tokens", "output_tokens", "total_tokens"))
            _require(inputs is not None and 1 <= inputs <= INPUT_CAP
                     and outputs is not None and 1 <= outputs <= VISION_RESERVE - INPUT_CAP
                     and total == inputs + outputs and dispatch["input_tokens"] == inputs
                     and dispatch["output_tokens"] == outputs, "INVALID_RECONCILED_FRAME_USAGE")
            conn.execute("UPDATE attempts SET content_reconciled=1 WHERE slot=?", (slot,))
            conn.execute("UPDATE metadata SET sealed_reason=NULL WHERE singleton=1")

    def _reviewable_attempts(self, prior, sealed_reason):
        slots = tuple(row["slot"] for row in prior)
        if self.continuation_window:
            successes = [row for row in prior if row["state"] == "validated"]
            _require(slots == tuple(FRAMES) and sealed_reason is None and bool(successes)
                     and all(row["state"] == "validated" or row["content_reconciled"] for row in prior),
                     "THREE_SETTLED_FRAMES_AND_VALID_EVIDENCE_REQUIRED")
            return successes, len(successes) != len(FRAMES)
        if slots == tuple(FRAMES) and sealed_reason is None and all(row["state"] == "validated" for row in prior):
            return prior, False
        # Continue only from a completed HTTP 200 whose usage is known and whose
        # frame was rejected by validation. Timeouts and uncertain sends stay sealed.
        if self.partial_window and sealed_reason == "provider_attempt_failed" and slots in (SLOTS[:2], SLOTS[:3]):
            failure = prior[-1]
            inputs, outputs, total = (failure[name] for name in ("input_tokens", "output_tokens", "total_tokens"))
            if (all(row["state"] == "validated" for row in prior[:-1]) and failure["state"] == "failed"
                    and failure["http_status"] == 200 and failure["error_code"] == "INVALID_PROVIDER_RESPONSE"
                    and inputs is not None and 1 <= inputs <= INPUT_CAP
                    and outputs is not None and 0 <= outputs <= VISION_RESERVE - INPUT_CAP
                    and total == inputs + outputs):
                return prior[:-1], True
        _require(False, "THREE_VALIDATED_FRAMES_OR_REVIEWABLE_PARTIAL_REQUIRED")

    def authorize_synthesis(self, data, *, dropped=None, accept_partial=False):
        from apps.ai.provider_privacy import redact_provider_text

        _require(type(data) is dict and set(data) == {
            "frames", "media", "observations", "approved", "requirements", "count", "deadline",
        } and data["media"] == EXPECTED_MEDIA and type(data["count"]) is int and data["count"] == 1
                 and data["deadline"] == self.deadline, "SYNTHETIC_SYNTHESIS_INPUT")
        requirements = data["requirements"]
        _require(type(requirements) is str and 1 <= len(requirements.strip()) <= 1200
                 and requirements == redact_provider_text(requirements), "SYNTHETIC_REQUIREMENTS")
        observations, approved = data["observations"], data["approved"]
        _require(type(observations) is list and bool(observations) and type(approved) is list
                 and len(approved) in ((0, 1) if self.partial_window else (1,)), "MANAGER_REVIEW_REQUIRED")
        _require((self.partial_window and dropped is None) or (
            type(dropped) is dict and set(dropped) == {"category", "certainty", "description", "frame_ids"}
            and type(dropped["description"]) is str and type(dropped["frame_ids"]) is list
            and len(dropped["frame_ids"]) == 1 and type(dropped["frame_ids"][0]) is str),
                 "DROPPED_OBSERVATION_SHAPE")
        observed_hashes = [_digest(item) for item in observations]
        approval_hashes = [_digest(item) for item in approved]
        dropped_hash = _digest(_wire_finding(dropped)) if dropped else None
        with self._write() as conn:
            metadata = self._metadata(conn)
            _require(metadata["synthesis_digest"] is None, "SYNTHESIS_REVIEW_CLOSED")
            prior = conn.execute("SELECT * FROM attempts ORDER BY number").fetchall()
            successful, partial = self._reviewable_attempts(prior, metadata["sealed_reason"])
            sources = [json.loads(row["finding_hashes"]) for row in successful]
            retained = {digest for source in sources for digest in source["observed"]}
            suggestions = {key: value for source in sources for key, value in source["suggestions"].items()}
            source_hashes = {digest for source in sources for digest in source["known"]}
            _require((dropped_hash is None or dropped_hash in source_hashes) and len(set(observed_hashes)) == len(observed_hashes)
                     and set(observed_hashes) <= retained and dropped_hash not in observed_hashes
                     and all(key in suggestions and dropped_hash != suggestions[key] for key in approval_hashes),
                     "REVIEWED_SYNTHESIS_PROVENANCE")
            cited = {ref for item in observations for ref in item[2].split("|")}
            cited.update(ref for item in approved for ref in item[0].split("|"))
            frame_map = {row["slot"]: row["timestamp_ms"] for row in successful if not partial or row["slot"] in cited}
            _require(accept_partial is partial and data["frames"] == frame_map, "REVIEWED_FRAME_COVERAGE")
            conn.execute("UPDATE metadata SET synthesis_digest=?, dropped_digest=? WHERE singleton=1",
                         (_digest(data), dropped_hash))

    def _wire(self, url, body, timeout, request):
        from apps.ai.groq_adapter import _wire_schema
        from apps.ai.live_generator import _schema as plan_schema
        from apps.ai.openai_adapter import _decode, _json as provider_json
        from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS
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
            instructions, reserved, data = _INSTRUCTIONS, VISION_RESERVE, None
            options = {"max_completion_tokens": 512, "reasoning_effort": "none"}
        else:
            slot, timestamp, reserved, data = "text", None, TEXT_RESERVE, request.data
            _require(len(body) + 1024 <= INPUT_CAP, "TEXT_INPUT_CAP")
            content = provider_json(data)
            model, schema_name, schema = TEXT_MODEL, _TEXT_SCHEMA, plan_schema(1)
            instructions = _SYNTHESIS_INSTRUCTIONS
            options = {"max_completion_tokens": 1024, "reasoning_effort": "low", "include_reasoning": False}
        expected = {
            "model": model, "messages": [{"role": "system", "content": instructions}, {"role": "user", "content": content}],
            "response_format": {"type": "json_schema", "json_schema": {
                "name": schema_name, "strict": True, "schema": _wire_schema(schema),
            }},
            "stream": False, **options,
        }
        _require(_json(_decode(body, 720_000)) == _json(expected), "WIRE_CONTRACT")
        return slot, model, timestamp, reserved, data

    def _claim(self, request):
        slot, model, timestamp, reserved, data = request
        with self._write() as conn:
            metadata = self._metadata(conn)
            prior = conn.execute("SELECT * FROM attempts ORDER BY number").fetchall()
            _require(len(prior) < len(SLOTS) and sum(row["reserved_tokens"] for row in prior) + reserved <= TOTAL_RESERVE,
                     "WINDOW_BUDGET")
            if slot == "text":
                self._reviewable_attempts(prior, metadata["sealed_reason"])
                _require(metadata["synthesis_digest"] is not None and _digest(data) == metadata["synthesis_digest"],
                         "REVIEWED_SYNTHESIS_CHANGED")
            else:
                _require(metadata["sealed_reason"] is None
                         and all(row["state"] == "validated"
                                 or (self.continuation_window and row["content_reconciled"]) for row in prior),
                         "PRIOR_OUTCOME_UNCERTAIN_OR_FAILED")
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
        from apps.ai.live_generator import _schema as plan_schema
        from apps.ai.live_runtime import OpenAIHttpsTransport
        from apps.ai.openai_adapter import LiveInput
        from apps.ai.providers import Feature
        from apps.ai.video_quality import is_observed, is_suggestion, review_observation
        from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS
        from apps.ai.video_vision import VisionInput

        _require((self.mode == "fake" and callable(fake_post)) or (self.mode == "live" and fake_post is None),
                 "TRANSPORT_MODE")
        actual_post = GroqHttpsTransport.post if fake_post is None else fake_post
        actual_generate = GroqChatCompletionsAdapter.generate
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
            _require(type(request) is VisionInput or (
                type(request) is LiveInput and request.feature == Feature.TASK_PLAN
                and request.schema_name == _TEXT_SCHEMA and request.instructions == _SYNTHESIS_INSTRUCTIONS
                and request.schema == plan_schema(1)
            ), "SYNTHETIC_ADAPTER_INPUT")
            ticket = {"slot": None, "status": None, "latency": None, "usage": (None,) * 5, "request": request}
            token = active.set(ticket)
            try:
                result = actual_generate(adapter, request, control)
                _require(ticket["slot"] is not None, "UNTRACKED_ADAPTER_RESULT")
                sources = None
                if type(request) is VisionInput:
                    finding = request.validate(result.raw_json)
                    sources = {"known": [], "observed": [], "suggestions": {}}
                    for item in finding["observations"]:
                        reviewed = review_observation({**item, "frame_ids": [finding["frame_id"]]})
                        wire = _wire_finding(reviewed)
                        digest = _digest(wire)
                        sources["known"].append(digest)
                        if is_observed(reviewed):
                            sources["observed"].append(digest)
                        if is_suggestion(reviewed):
                            sources["suggestions"][_digest(wire[2:])] = digest
            except BaseException as error:
                if ticket["slot"] is not None:
                    code = error.code.value if isinstance(error, AIError) else "OUTCOME_UNKNOWN"
                    recovery = ({"recoverable_frame_content": True}
                                if self.continuation_window and type(request) is VisionInput
                                and isinstance(error, GroqInvalidFrameObservations) else None)
                    self._complete(ticket, finding_hashes=recovery, error_code=code)
                raise
            else:
                self._complete(ticket, finding_hashes=sources)
                return result
            finally:
                active.reset(token)

        with (patch.object(GroqHttpsTransport, "post", post),
              patch.object(GroqChatCompletionsAdapter, "generate", generate),
              patch.object(OpenAIHttpsTransport, "post", reject_openai)):
            yield
