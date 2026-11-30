"""Offline guard tests using the actual Groq adapters and a fake I/O boundary."""

import json
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import django

from ai_video_acceptance_guard import (
    GROQ_ENDPOINT,
    TEXT_MODEL,
    TOTAL_RESERVE,
    VISION_MODEL,
    VISION_RESERVE,
    WINDOW_KIND,
    ControlledVideoGuard,
    GuardDenied,
)
from ai_video_acceptance_runner import AcceptanceStop, verify_receipts

django.setup()

from apps.ai.errors import AIError, ErrorCode
from apps.ai.groq_adapter import (
    GroqChatCompletionsAdapter,
    GroqConfig,
    GroqHttpsTransport,
    GroqTransportResponse,
)
from apps.ai.live_generator import _schema, parse_live_plan
from apps.ai.live_runtime import OpenAIHttpsTransport
from apps.ai.openai_adapter import LiveInput
from apps.ai.providers import Feature, RequestControl
from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS
from apps.ai.video_vision import GroqVisionAdapter, VisionConfig, vision_request


class ControlledVideoGuardTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.path = Path(temporary.name) / "window.sqlite"
        self.now = self.uptime = 200
        self.requirements = "Tạo đúng một việc dựng intro tổng hợp."
        self.config = {
            "run_id": "offline-tests", "mode": "fake", "requirements": self.requirements,
            "deadline": None, "_clock": lambda: (self.now, self.uptime),
        }
        self.frames = {
            f"F{index + 1}": (timestamp, b"\xff\xd8" + bytes([index]) + b"\xff\xd9")
            for index, timestamp in enumerate((0, 3000))
        }
        page = patch("ai_video_acceptance_guard.FRAMES", {
            ref: (timestamp, sha256(image).hexdigest()) for ref, (timestamp, image) in self.frames.items()
        })
        page.start()
        self.addCleanup(page.stop)
        self.guard = ControlledVideoGuard.create(self.path, **self.config)
        self.transport = GroqHttpsTransport("offline-placeholder-key")
        self.vision = GroqVisionAdapter(config=VisionConfig(enabled=True), transport=self.transport)
        self.text = GroqChatCompletionsAdapter(config=GroqConfig(enabled=True), transport=self.transport)
        self.calls = []

    def vision_input(self, ref="F1"):
        timestamp, image = self.frames[ref]
        return vision_request(frame_id=ref, timestamp_ms=timestamp, jpeg_bytes=image)

    def text_input(self, refs=("F1",), **edits):
        data = {"frames": {ref: self.frames[ref][0] for ref in refs},
                "observations": [["GRAPHICS", "OBSERVED", ref, "Hình nằm bên phải."] for ref in refs],
                "requirements": self.requirements, "count": 1, "deadline": None}
        return LiveInput(feature=Feature.TASK_PLAN, data={**data, **edits}, schema=_schema(1),
                         schema_name="hustlytasker_video_task_plan_v1", instructions=_SYNTHESIS_INSTRUCTIONS,
                         validate=lambda raw: parse_live_plan(raw, count=1, deadline=None))

    def advance(self, seconds=61):
        self.now += seconds
        self.uptime += seconds

    def provider_receipt(self, slot="F1"):
        return json.loads(self.path.with_name(f"provider-response-{slot}.json").read_text(encoding="utf-8"))

    def fake_post(self, transport, *, url, body, **kwargs):
        self.assertEqual(url, GROQ_ENDPOINT)
        request = json.loads(body)
        content = request["messages"][1]["content"]
        model = request["model"]
        self.calls.append(model)
        if model == VISION_MODEL:
            raw = {**json.loads(content[0]["text"]), "observations": [{
                "category": "GRAPHICS", "certainty": "OBSERVED", "description": "Hình nằm bên phải.",
            }]}
        else:
            raw = {"tasks": [{"title": "Dựng intro", "description": "Giữ nền xanh.", "priority": "MEDIUM",
                              "estimated_hours": 2}], "assumptions": [], "warnings": []}
        input_tokens, output_tokens = (908, 355) if model == VISION_MODEL else (400, 80)
        usage = {"prompt_tokens": input_tokens, "completion_tokens": output_tokens,
                 "total_tokens": input_tokens + output_tokens, "queue_time": 0.016, "total_time": 0.27}
        if model == TEXT_MODEL:
            usage.update(prompt_tokens_details={"cached_tokens": 5},
                         completion_tokens_details={"reasoning_tokens": 8})
        return GroqTransportResponse(200, json.dumps({
            "object": "chat.completion", "model": model,
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": json.dumps(raw)}}],
            "usage": usage,
        }).encode())

    def test_only_one_vision_and_one_synthesis_preserve_raw_usage(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            with self.assertRaises(AIError):
                self.vision.generate(self.vision_input("F2"), RequestControl())
            self.vision.generate(self.vision_input(), RequestControl())
            self.advance()
            with self.assertRaises(AIError):
                self.vision.generate(self.vision_input("F2"), RequestControl())
            self.text.generate(self.text_input(), RequestControl())
            self.advance()
            with self.assertRaises(AIError):
                self.text.generate(self.text_input(), RequestControl())
        self.guard.seal()
        self.assertEqual(self.calls, [VISION_MODEL, TEXT_MODEL])
        receipt = self.guard.snapshot()
        self.assertEqual(receipt["window_kind"], WINDOW_KIND)
        self.assertEqual(receipt["attempt_count"], 2)
        self.assertEqual(receipt["reserved_tokens"], TOTAL_RESERVE)
        self.assertEqual(receipt["sealed_reason"], "finished")
        for row in receipt["attempts"]:
            self.assertEqual(row["state"], "validated")
            self.assertEqual(row["http_status"], 200)
        vision, synthesis = receipt["attempts"]
        self.assertEqual(vision["reserved_tokens"], VISION_RESERVE)
        self.assertEqual((vision["input_tokens"], vision["output_tokens"], vision["total_tokens"]), (908, 355, 1263))
        self.assertIsNone(vision["cached_tokens"])
        self.assertIsNone(vision["reasoning_tokens"])
        self.assertEqual((synthesis["output_tokens"], synthesis["reasoning_tokens"]), (80, 8))
        self.assertEqual(synthesis["cached_tokens"], 5)
        capture = self.provider_receipt()
        self.assertEqual((capture["capture_status"], capture["timestamp_ms"], capture["http_status"]),
                         ("captured", 0, 200))
        self.assertEqual(capture["response"]["usage"], {
            "prompt_tokens": 908, "completion_tokens": 355, "total_tokens": 1263,
            "queue_time": 0.016, "total_time": 0.27,
        })
        choice = capture["response"]["choices"][0]
        self.assertEqual(json.loads(choice["message"]["content"])["observations"][0]["description"],
                         "Hình nằm bên phải.")
        self.assertEqual(self.provider_receipt("text")["response"]["usage"]["completion_tokens_details"],
                         {"reasoning_tokens": 8})

    def test_scheduler_checks_both_clocks_and_disallows_duplicate_frame_after_restart(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            self.vision.generate(self.vision_input(), RequestControl())
        resumed = ControlledVideoGuard.open(self.path, **self.config)
        with resumed.guarded_transport(fake_post=self.fake_post):
            self.now += 90
            self.uptime += 60
            with self.assertRaises(AIError):
                self.text.generate(self.text_input(), RequestControl())
            self.uptime += 1
            with self.assertRaises(AIError):
                self.vision.generate(self.vision_input(), RequestControl())
            self.text.generate(self.text_input(), RequestControl())
        self.assertEqual(self.calls, [VISION_MODEL, TEXT_MODEL])
        self.assertEqual(resumed.snapshot()["attempt_count"], 2)

    def test_pending_claim_survives_restart_and_create_cannot_overwrite_it(self):
        self.guard._claim(("F1", VISION_MODEL, 0, VISION_RESERVE, None))
        with self.assertRaises(FileExistsError):
            ControlledVideoGuard.create(self.path, **self.config)
        resumed = ControlledVideoGuard.open(self.path, **self.config)
        self.advance()
        with resumed.guarded_transport(fake_post=self.fake_post), self.assertRaises(AIError):
            self.vision.generate(self.vision_input("F2"), RequestControl())
        self.assertEqual(resumed.snapshot()["attempts"][0]["state"], "claimed")
        self.assertEqual(self.calls, [])

    def test_concurrent_claims_share_one_durable_allowance(self):
        resumed = ControlledVideoGuard.open(self.path, **self.config)
        barrier = threading.Barrier(2, timeout=5)

        def claim(guard):
            barrier.wait()
            try:
                return guard._claim(("F1", VISION_MODEL, 0, VISION_RESERVE, None))
            except GuardDenied:
                return "denied"

        with ThreadPoolExecutor(max_workers=2) as pool:
            result = list(pool.map(claim, (self.guard, resumed)))
        self.assertCountEqual(result, ["F1", "denied"])
        self.assertEqual(resumed.snapshot()["attempt_count"], 1)

    def test_timeout_consumes_attempt_and_seals_window(self):
        def timeout(*args, **kwargs):
            self.calls.append(VISION_MODEL)
            raise TimeoutError

        with self.guard.guarded_transport(fake_post=timeout):
            with self.assertRaises(AIError) as raised:
                self.vision.generate(self.vision_input(), RequestControl())
            self.advance()
            with self.assertRaises(AIError):
                self.vision.generate(self.vision_input("F2"), RequestControl())
        self.assertEqual(raised.exception.code, ErrorCode.PROVIDER_TIMEOUT)
        self.guard.seal("workflow_failed")
        receipt = self.guard.snapshot()
        self.assertEqual(receipt["sealed_reason"], "provider_attempt_failed")
        self.assertEqual(receipt["attempts"][0]["error_code"], ErrorCode.PROVIDER_TIMEOUT.value)
        self.assertEqual(self.calls, [VISION_MODEL])

    def test_429_consumes_attempt_and_records_sanitized_status(self):
        with self.guard.guarded_transport(fake_post=lambda *a, **k: GroqTransportResponse(429, b"", "2")):
            with self.assertRaises(AIError) as raised:
                self.vision.generate(self.vision_input(), RequestControl())
        self.assertEqual(raised.exception.code, ErrorCode.RATE_LIMITED)
        self.assertEqual(self.guard.snapshot()["attempts"][0]["http_status"], 429)
        capture = self.provider_receipt()
        self.assertEqual((capture["capture_status"], capture["http_status"]), ("body_unavailable", 429))
        self.assertNotIn("response", capture)

    def test_http_ok_with_invalid_response_seals_at_actual_adapter_validation(self):
        invalid = GroqTransportResponse(200, b'{"error": "not a valid provider envelope"}')
        with self.guard.guarded_transport(fake_post=lambda *a, **k: invalid), self.assertRaises(AIError):
            self.vision.generate(self.vision_input(), RequestControl())
        receipt = self.guard.snapshot()
        self.assertEqual(receipt["attempts"][0]["state"], "failed")
        self.assertEqual(receipt["attempts"][0]["http_status"], 200)
        self.assertEqual(receipt["sealed_reason"], "provider_attempt_failed")

    def test_invalid_model_output_keeps_content_and_usage_without_credentials(self):
        usage = {"prompt_tokens": 908, "completion_tokens": 355, "total_tokens": 1263, "prompt_time": 0.003}
        body = json.dumps({
            "object": "chat.completion", "model": VISION_MODEL,
            "headers": {"Authorization": "Bearer offline-placeholder-key"},
            "usage": {**usage, "Authorization": "Bearer offline-placeholder-key"},
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": "Không phải JSON\nAuthorization: Bearer offline-placeholder-key",
                "reasoning": "not retained",
            }}],
        }).encode()
        invalid = GroqTransportResponse(200, body)
        with self.guard.guarded_transport(fake_post=lambda *a, **k: invalid), self.assertRaises(AIError):
            self.vision.generate(self.vision_input(), RequestControl())
        capture = self.provider_receipt()
        self.assertEqual(capture["response"]["usage"], usage)
        self.assertEqual(capture["response"]["choices"][0]["message"], {
            "role": "assistant", "content": "Không phải JSON\n[redacted]",
        })
        self.assertEqual(capture["body_sha256"], sha256(body).hexdigest())
        self.assertNotIn("offline-placeholder-key", json.dumps(capture))
        self.assertNotIn("headers", capture["response"])
        self.assertEqual(self.guard.snapshot()["attempts"][0]["state"], "failed")

    def test_unparseable_envelope_keeps_hash_but_no_raw_body(self):
        body = b"{Authorization: Bearer offline-placeholder-key"
        invalid = GroqTransportResponse(200, body)
        with self.guard.guarded_transport(fake_post=lambda *a, **k: invalid), self.assertRaises(AIError):
            self.vision.generate(self.vision_input(), RequestControl())
        capture = self.provider_receipt()
        self.assertEqual(capture["capture_status"], "invalid_or_oversize_envelope")
        self.assertEqual((capture["body_bytes"], capture["body_sha256"]), (len(body), sha256(body).hexdigest()))
        self.assertNotIn("response", capture)
        self.assertNotIn("offline-placeholder-key", json.dumps(capture))

    def test_provider_response_receipt_cannot_be_overwritten(self):
        path = self.path.with_name("provider-response-F1.json")
        path.write_text("prior receipt", encoding="utf-8")
        with self.guard.guarded_transport(fake_post=self.fake_post), self.assertRaises(AIError):
            self.vision.generate(self.vision_input(), RequestControl())
        self.assertEqual(path.read_text(encoding="utf-8"), "prior receipt")
        self.assertEqual(self.guard.snapshot()["attempt_count"], 0)
        self.assertEqual(self.calls, [])

    def test_bad_media_and_other_provider_blocked_before_dispatch(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            with self.assertRaises(AIError):
                self.vision.generate(vision_request(frame_id="F1", timestamp_ms=0,
                                                    jpeg_bytes=b"\xff\xd8other\xff\xd9"), RequestControl())
            with self.assertRaises(GuardDenied):
                OpenAIHttpsTransport.post(None)
        self.assertEqual(self.guard.snapshot()["attempt_count"], 0)
        self.assertEqual(self.calls, [])

    def test_synthesis_rejects_unverified_findings_and_requirements(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            self.vision.generate(self.vision_input(), RequestControl())
            self.advance()
            for edits in ({"observations": [["INJECTED"]]}, {"requirements": "Other brief"}, {"count": 2}):
                with self.subTest(edits=edits), self.assertRaises(AIError):
                    self.text.generate(self.text_input(**edits), RequestControl())
        self.assertEqual(self.calls, [VISION_MODEL])
        self.assertEqual(self.guard.snapshot()["attempt_count"], 1)

    def test_seal_preserved_across_reopen_and_mode_cannot_change(self):
        self.guard.seal("workflow_failed")
        self.guard.seal("finished")
        resumed = ControlledVideoGuard.open(self.path, **self.config)
        with resumed.guarded_transport(fake_post=self.fake_post), self.assertRaises(AIError):
            self.vision.generate(self.vision_input(), RequestControl())
        with self.assertRaises(GuardDenied):
            ControlledVideoGuard.open(self.path, **(self.config | {"mode": "live", "_clock": None}))
        self.assertEqual(resumed.snapshot()["sealed_reason"], "workflow_failed")
        self.assertEqual(self.calls, [])


class RetestApprovalTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.stage = Path(temporary.name).resolve()
        stage = patch("ai_video_acceptance_runner.RETEST_STAGE", self.stage)
        stage.start()
        self.addCleanup(stage.stop)
        self.run_id = "1234567890abcdef1234567890abcdef"
        self.run = self.stage / ("live-" + self.run_id)
        self.run.mkdir()
        self.args = SimpleNamespace(
            mode="live", run_id=self.run_id, system_id="7777777777777777777", ledger=self.run / "dispatch.sqlite",
            result=self.run / "result.json", live_approval=self.run / "live-approval.json",
        )
        self.latch = self.stage / "video-retest-once.json"
        self.latch.write_text(json.dumps({"window_kind": WINDOW_KIND, "run_id": self.run_id}), encoding="utf-8")
        self.approval = {
            "window_kind": WINDOW_KIND, "run_id": self.run_id, "system_id": self.args.system_id,
            "max_vision_requests": 1, "max_synthesis_requests": 1, "min_spacing_seconds": 61, "api_budget_usd": "0",
            "owner_retest_approved": True, "free_tier_confirmed": True, "model_access_confirmed": True,
            "quota_confirmed": True, "rehearsal_verified": True,
        }

    def test_new_owner_approval_and_latch_are_required(self):
        with self.assertRaisesRegex(AcceptanceStop, "LIVE_RETEST_APPROVAL_MISSING"):
            verify_receipts(self.args)
        old = {key: self.approval[key] for key in ("run_id", "system_id", "free_tier_confirmed",
                                                   "model_access_confirmed", "quota_confirmed", "rehearsal_verified")}
        self.args.live_approval.write_text(json.dumps(old), encoding="utf-8")
        with self.assertRaisesRegex(AcceptanceStop, "LIVE_RETEST_APPROVAL_DOES_NOT_MATCH"):
            verify_receipts(self.args)
        self.args.live_approval.write_text(json.dumps(self.approval), encoding="utf-8")
        self.latch.write_text(json.dumps({"window_kind": WINDOW_KIND, "run_id": "other-run"}), encoding="utf-8")
        with self.assertRaisesRegex(AcceptanceStop, "LIVE_RETEST_LATCH_DOES_NOT_MATCH"):
            verify_receipts(self.args)
        self.latch.write_text(json.dumps({"window_kind": WINDOW_KIND, "run_id": self.run_id}), encoding="utf-8")
        verify_receipts(self.args)

    def test_preexisting_run_ledger_is_refused(self):
        self.args.ledger.touch()
        with self.assertRaisesRegex(AcceptanceStop, "RETEST_RECEIPT_PATH"):
            verify_receipts(self.args)


if __name__ == "__main__":
    unittest.main()
