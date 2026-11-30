"""One-shot egress guard for the isolated synthetic video acceptance runner."""

import base64
import binascii
import json
import math
import os
import re
import sqlite3
import time
from contextlib import closing, contextmanager
from contextvars import ContextVar
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch


CLIP_SHA256 = "337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633"
FRAMES = {
    "F1": (0, "91a9cc6866614acafce01b17e1b17ab0953071735f47e48c3222463abebac2e9"),
}

WINDOW_KIND = "groq-vision-token-accounting-retest-v1"
VISION_MODEL = "qwen/qwen3.8-27b"
TEXT_MODEL = "openai/gpt-oss-120b"
GROQ_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
MIN_SPACING_SECONDS = 61
INPUT_CAP = 4096
VISION_RESERVE = 4608
TEXT_RESERVE = 5120
TOTAL_RESERVE = VISION_RESERVE + TEXT_RESERVE
_JPEG_PREFIX = "data:image/jpeg;base64,"
_VISION_SCHEMA = "hustlytasker_video_frame_v1"
_TEXT_SCHEMA = "hustlytasker_video_task_plan_v1"
_RUN_ID = re.compile(r"[a-zA-Z0-9_-]{1,80}\Z")
_CAPTURE_LIMIT = 131072
_PRIVATE_FIELD = re.compile(
    r"(?:authorization|proxy[_ -]?authorization|headers?|cookies?|set[_ -]?cookie|"
    r"api[_ -]?key|access[_ -]?token|refresh[_ -]?token|password|secret)\Z", re.I,
)
_INLINE_CREDENTIAL = re.compile(
    r"\b(?:authorization|proxy[_ -]?authorization)[\"']?\s*[:=][^\r\n]*"
    r"|\bbearer\s+[A-Za-z0-9._~+/=-]+|\b(?:gsk_|sk-)[A-Za-z0-9_-]{12,}\b", re.I,
)

_LEDGER_SCHEMA = """
CREATE TABLE metadata (singleton INTEGER PRIMARY KEY CHECK(singleton = 1),
                       config TEXT NOT NULL, sealed_reason TEXT);
CREATE TABLE attempts (
    number INTEGER PRIMARY KEY CHECK(number BETWEEN 1 AND 2),
    slot TEXT NOT NULL UNIQUE CHECK(slot IN ('F1', 'text')),
    model TEXT NOT NULL,
    timestamp_ms INTEGER,
    reserved_tokens INTEGER NOT NULL CHECK(reserved_tokens IN (4608, 5120)),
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
    finding_hashes TEXT
);
"""


class GuardDenied(RuntimeError):
    """The controlled window did not authorize dispatch."""


def _require(condition, code):
    if not condition:
        raise GuardDenied(code)


def _json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _digest(value):
    return sha256(_json(value).encode("utf-8")).hexdigest()


def _default_clock():
    return time.time(), time.monotonic()


def _safe_usage(envelope):
    try:
        value = envelope["usage"]
        cached = value.get("prompt_tokens_details")
        reasoning = value.get("completion_tokens_details")
        counts = (
            value.get("prompt_tokens"), value.get("completion_tokens"), value.get("total_tokens"),
            cached.get("cached_tokens") if isinstance(cached, dict) else None,
            reasoning.get("reasoning_tokens") if isinstance(reasoning, dict) else None,
        )
        return tuple(count if type(count) is int and 0 <= count <= 2**31 - 1 else None for count in counts)
    except (AttributeError, ValueError, TypeError, KeyError, RecursionError):
        return None, None, None, None, None


def redact_receipt(value, key, depth=0):
    # The response is size-bounded; also bound nesting before copying JSON.
    if depth >= 24:
        return "[nesting limit]"
    if type(value) is dict:
        return {
            name: redact_receipt(item, key, depth + 1)
            for name, item in value.items()
            if not _PRIVATE_FIELD.fullmatch(name) and not _INLINE_CREDENTIAL.search(name)
            and (not key or key not in name)
        }
    if type(value) is list:
        return [redact_receipt(item, key, depth + 1) for item in value]
    if type(value) is str:
        return _INLINE_CREDENTIAL.sub("[redacted]", value.replace(key, "[redacted]") if key else value)
    if type(value) is float and not math.isfinite(value):
        return "[non-finite number]"
    return value


def _provider_response_fields(envelope, key):
    fields = {name: envelope[name] for name in ("object", "model", "usage") if name in envelope}
    if type(envelope.get("choices")) is list:
        fields["choices"] = []
        for choice in envelope["choices"]:
            if type(choice) is not dict:
                continue
            selected = {name: choice[name] for name in ("index", "finish_reason") if name in choice}
            if type(choice.get("message")) is dict:
                selected["message"] = {
                    name: choice["message"][name] for name in ("role", "content", "refusal")
                    if name in choice["message"]
                }
            fields["choices"].append(selected)
    return redact_receipt(fields, key)


class ControlledVideoGuard:
    """Keep quota and attempt state across callers independently of the app ledger."""

    def __init__(self, ledger_path, *, run_id, mode, requirements, deadline, _clock=None):
        _require(type(run_id) is str and _RUN_ID.fullmatch(run_id), "WINDOW_ID")
        _require(mode in ("fake", "live"), "WINDOW_MODE")
        _require(type(requirements) is str and 1 <= len(requirements) <= 1200, "SYNTHETIC_REQUIREMENTS")
        _require(deadline is None or type(deadline) is str and len(deadline) <= 35, "SYNTHETIC_DEADLINE")
        _require(_clock is None or mode == "fake", "LIVE_REQUIRES_REAL_CLOCK")
        self.path = Path(ledger_path).absolute()
        self.run_id = run_id
        self.mode = mode
        self.requirements = requirements
        self.deadline = deadline
        self.clock = _clock if _clock is not None else _default_clock
        self.config = _json({
            "window_kind": WINDOW_KIND, "run": run_id, "mode": mode, "clip": CLIP_SHA256, "frames": FRAMES,
            "requirements_sha256": _digest(requirements), "deadline": deadline,
        })

    @classmethod
    def create(cls, ledger_path, **config):
        guard = cls(ledger_path, **config)
        with os.fdopen(os.open(guard.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb"):
            pass
        with guard._connection() as conn:
            conn.executescript(_LEDGER_SCHEMA)
            conn.execute("INSERT INTO metadata (singleton, config) VALUES (1, ?)", (guard.config,))
        return guard

    @classmethod
    def open(cls, ledger_path, **config):
        guard = cls(ledger_path, **config)
        guard.snapshot()
        return guard

    @contextmanager
    def _connection(self):
        _require(self.path.is_file() and not self.path.is_symlink(), "WINDOW_LEDGER_MISSING")
        with closing(sqlite3.connect(f"{self.path.as_uri()}?mode=rw", uri=True, isolation_level=None)) as conn:
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA synchronous=FULL")
            yield conn

    @contextmanager
    def _write(self):
        with self._connection() as conn:
            conn.execute("BEGIN IMMEDIATE")
            try:
                yield conn
            except BaseException:
                conn.rollback()
                raise
            else:
                conn.commit()

    def _metadata(self, conn):
        row = conn.execute("SELECT config, sealed_reason FROM metadata WHERE singleton = 1").fetchone()
        _require(row is not None and row["config"] == self.config, "WINDOW_IDENTITY_CHANGED")
        return row

    def _wire(self, url, body, timeout, instructions):
        _require(url == GROQ_ENDPOINT, "ENDPOINT")
        _require(type(body) is bytes and len(body) <= 720_000, "WIRE_SIZE")
        _require(type(timeout) in (int, float) and 0 < timeout <= 120, "DEADLINE")
        try:
            request = json.loads(body)
            model = request["model"]
            schema = request["response_format"]
            strict = schema["json_schema"]
            system, user = request["messages"]
            _require(set(system) == set(user) == {"role", "content"} and system["role"] == "system"
                     and system["content"] == instructions and user["role"] == "user", "WIRE_MESSAGES")
            _require(set(schema) == {"type", "json_schema"} and set(strict) == {"name", "strict", "schema"}
                     and type(strict["schema"]) is dict and schema["type"] == "json_schema"
                     and strict["strict"] is True and request["stream"] is False,
                     "WIRE_SCHEMA")
            common = {"model", "messages", "response_format", "max_completion_tokens", "reasoning_effort", "stream"}
            if model == VISION_MODEL:
                _require(set(request) == common and strict["name"] == _VISION_SCHEMA
                         and request["max_completion_tokens"] == 512 and request["reasoning_effort"] == "none",
                         "VISION_WIRE_CONTRACT")
                hint, image = user["content"]
                frame = json.loads(hint["text"])
                slot, timestamp = frame["frame_id"], frame["timestamp_ms"]
                frame_spec = FRAMES.get(slot)
                image_url = image["image_url"]["url"]
                _require(set(hint) == {"type", "text"} and hint["type"] == "text"
                         and set(frame) == {"frame_id", "timestamp_ms"} and type(timestamp) is int
                         and set(image) == {"type", "image_url"} and image["type"] == "image_url"
                         and set(image["image_url"]) == {"url"}
                         and isinstance(image_url, str) and image_url.startswith(_JPEG_PREFIX)
                         and frame_spec is not None and timestamp == frame_spec[0], "FRAME_IDENTITY")
                wire_jpeg = image_url[len(_JPEG_PREFIX):]
                image_bytes = base64.b64decode(wire_jpeg, validate=True)
                _require(sha256(image_bytes).hexdigest() == frame_spec[1], "FRAME_SHA256")
                # The encoder counts the non-image envelope bytes, 512 framing bytes
                # and 2,048 image tokens against its 4,096 input ceiling.
                _require(len(body) - len(wire_jpeg) + 512 + 2048 <= INPUT_CAP, "VISION_INPUT_CAP")
                return slot, model, timestamp, VISION_RESERVE, None
            _require(model == TEXT_MODEL and set(request) == common | {"include_reasoning"}
                     and strict["name"] == _TEXT_SCHEMA and request["include_reasoning"] is False
                     and request["max_completion_tokens"] == 1024 and request["reasoning_effort"] == "low"
                     and len(body) + 1024 <= INPUT_CAP, "SYNTHESIS_WIRE_CONTRACT")
            data = json.loads(user["content"])
            _require(set(data) == {"frames", "observations", "requirements", "count", "deadline"}
                     and type(data["count"]) is int and data["count"] == 1
                     and data["requirements"] == self.requirements and data["deadline"] == self.deadline,
                     "SYNTHETIC_SYNTHESIS_INPUT")
            return "text", model, None, TEXT_RESERVE, data
        except (KeyError, ValueError, TypeError, IndexError, AttributeError, binascii.Error, RecursionError):
            raise GuardDenied("INVALID_WIRE_SHAPE") from None

    def _claim(self, request):
        slot, model, timestamp, reserved, data = request
        with self._write() as conn:
            window = self._metadata(conn)
            _require(window["sealed_reason"] is None, "WINDOW_SEALED")
            prior = conn.execute("SELECT * FROM attempts ORDER BY number").fetchall()
            _require(all(row["state"] == "validated" for row in prior), "PRIOR_OUTCOME_UNCERTAIN_OR_FAILED")
            _require(not any(row["slot"] == "text" for row in prior), "SYNTHESIS_ALREADY_SENT")
            _require(not any(row["slot"] == slot for row in prior), "FRAME_ALREADY_SENT")
            _require(len(prior) < 2 and sum(row["reserved_tokens"] for row in prior) + reserved <= TOTAL_RESERVE,
                     "WINDOW_BUDGET")
            if slot == "text":
                actual = data["observations"]
                _require(type(actual) is list and bool(prior) and data["frames"] == {
                    row["slot"]: row["timestamp_ms"] for row in prior
                } and [_digest(row) for row in actual] == [
                    digest for row in prior for digest in json.loads(row["finding_hashes"])
                ], "SYNTHESIS_FRAMES_AND_FINDINGS")
            else:
                _require(slot == "F1" and not prior, "FRAME_SEQUENCE")
            now, uptime = self.clock()
            if prior:
                _require(now - prior[-1]["claimed_at"] >= MIN_SPACING_SECONDS
                         and uptime - prior[-1]["claimed_uptime"] >= MIN_SPACING_SECONDS, "QUOTA_WINDOW")
            conn.execute("""INSERT INTO attempts
                         (number, slot, model, timestamp_ms, reserved_tokens, claimed_at, claimed_uptime, state)
                         VALUES (?, ?, ?, ?, ?, ?, ?, 'claimed')""",
                         (len(prior) + 1, slot, model, timestamp, reserved, now, uptime))
        return slot

    def _complete(self, ticket, *, finding_hashes=None, error_code=None):
        state = "validated" if error_code is None else "failed"
        with self._write() as conn:
            self._metadata(conn)
            updated = conn.execute("""UPDATE attempts SET state=?, http_status=?, latency_ms=?,
                                   input_tokens=?, output_tokens=?, total_tokens=?, cached_tokens=?, reasoning_tokens=?,
                                   error_code=?, finding_hashes=? WHERE slot=? AND state='claimed'""",
                                   (state, ticket["status"], ticket["latency"], *ticket["usage"], error_code,
                                    _json(finding_hashes) if finding_hashes is not None else None, ticket["slot"]))
            _require(updated.rowcount == 1, "ATTEMPT_STATE")
            if error_code is not None:
                conn.execute("UPDATE metadata SET sealed_reason='provider_attempt_failed' WHERE singleton=1")

    def _record_response(self, receipt, ticket, request, response, key):
        from apps.ai.errors import AIError
        from apps.ai.openai_adapter import _decode

        slot, model, timestamp, reserved, _ = request
        body = response.body
        evidence = {
            "window_kind": WINDOW_KIND, "run_id": self.run_id, "mode": self.mode,
            "slot": slot, "expected_model": model, "timestamp_ms": timestamp, "reserved_tokens": reserved,
            "http_status": ticket["status"], "latency_ms": ticket["latency"],
            "capture_status": "body_unavailable",
        }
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

        # The wrapper creates the restricted run directory before starting us.
        # Never overwrite evidence even when the underlying request was rejected.
        encoded = json.dumps(evidence, ensure_ascii=True, allow_nan=False, indent=2) + "\n"
        with os.fdopen(os.open(receipt, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())

    def seal(self, reason="finished"):
        _require(reason in ("finished", "workflow_failed"), "SEAL_REASON")
        with self._write() as conn:
            self._metadata(conn)
            conn.execute("UPDATE metadata SET sealed_reason=? WHERE singleton=1 AND sealed_reason IS NULL", (reason,))

    def snapshot(self):
        with self._connection() as conn:
            conn.execute("BEGIN")
            reason = self._metadata(conn)["sealed_reason"]
            rows = conn.execute("""SELECT slot, model, timestamp_ms, reserved_tokens, claimed_at, state,
                                http_status, latency_ms, input_tokens, output_tokens, total_tokens,
                                cached_tokens, reasoning_tokens, error_code
                                FROM attempts ORDER BY number""")
            attempts = [dict(row) for row in rows]
        return {
            "window_kind": WINDOW_KIND, "run_id": self.run_id, "mode": self.mode, "sealed_reason": reason,
            "attempts": attempts,
            "attempt_count": len(attempts), "reserved_tokens": sum(row["reserved_tokens"] for row in attempts),
        }

    @contextmanager
    def guarded_transport(self, *, fake_post=None):
        """Intercept the actual adapter POST and receive local schema validation."""
        from apps.ai.errors import AIError
        from apps.ai.groq_adapter import GroqChatCompletionsAdapter, GroqHttpsTransport
        from apps.ai.live_runtime import OpenAIHttpsTransport
        from apps.ai.live_generator import _schema as task_plan_schema
        from apps.ai.openai_adapter import LiveInput
        from apps.ai.provider_privacy import redact_provider_text
        from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS
        from apps.ai.video_vision import _INSTRUCTIONS, VisionInput

        _require((self.mode == "fake" and callable(fake_post)) or (self.mode == "live" and fake_post is None),
                 "TRANSPORT_MODE")
        actual_post = GroqHttpsTransport.post if fake_post is None else fake_post
        actual_generate = GroqChatCompletionsAdapter.generate
        active = ContextVar("controlled_video_attempt", default=None)

        def reject_other_provider(*args, **kwargs):
            raise GuardDenied("PROVIDER_NOT_AUTHORIZED")

        def post(transport, *, url, body, timeout_seconds, max_response_bytes, control):
            ticket = active.get()
            _require(ticket is not None and ticket["slot"] is None, "NO_AUTHORIZED_ADAPTER_CALL")
            request = self._wire(url, body, timeout_seconds, ticket["instructions"])
            receipt = self.path.with_name(f"provider-response-{request[0]}.json")
            _require(not receipt.exists() and not receipt.is_symlink(), "RESPONSE_RECEIPT_EXISTS")
            control.check()
            ticket["slot"] = self._claim(request)
            start = time.perf_counter()
            try:
                response = actual_post(transport, url=url, body=body, timeout_seconds=timeout_seconds,
                                       max_response_bytes=max_response_bytes, control=control)
            finally:
                ticket["latency"] = round((time.perf_counter() - start) * 1000)
            status = response.status_code
            if type(status) is int and 100 <= status <= 599:
                ticket["status"] = status
            self._record_response(receipt, ticket, request, response, transport._key)
            return response

        def generate(adapter, request, control):
            _require(active.get() is None, "NESTED_ADAPTER_CALL")
            _require(type(request) is VisionInput or (
                type(request) is LiveInput and request.schema_name == _TEXT_SCHEMA
                and request.instructions == _SYNTHESIS_INSTRUCTIONS and request.schema == task_plan_schema(1)
            ), "SYNTHETIC_ADAPTER_INPUT")
            ticket = {"slot": None, "status": None, "latency": None, "usage": (None,) * 5,
                      "instructions": _INSTRUCTIONS if type(request) is VisionInput else _SYNTHESIS_INSTRUCTIONS}
            token = active.set(ticket)
            try:
                result = actual_generate(adapter, request, control)
                _require(ticket["slot"] is not None, "UNTRACKED_ADAPTER_RESULT")
                if ticket["slot"] == "text":
                    hashes = None
                else:
                    finding = request.validate(result.raw_json)
                    hashes = [
                        _digest([row["category"], row["certainty"], finding["frame_id"],
                                 redact_provider_text(row["description"])])
                        for row in finding["observations"]
                    ]
            except BaseException as error:
                if ticket["slot"] is not None:
                    code = error.code.value if isinstance(error, AIError) else "OUTCOME_UNKNOWN"
                    self._complete(ticket, error_code=code)
                raise
            else:
                self._complete(ticket, finding_hashes=hashes)
                return result
            finally:
                active.reset(token)

        with (patch.object(GroqHttpsTransport, "post", post),
              patch.object(GroqChatCompletionsAdapter, "generate", generate),
              patch.object(OpenAIHttpsTransport, "post", reject_other_provider)):
            yield
