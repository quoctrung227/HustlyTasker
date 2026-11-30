"""Offline checks of the final video window using actual adapters and fake I/O."""

import json
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import django

from ai_video_acceptance_guard import GuardDenied
from ai_video_multiframe_live_guard import (
    CONTINUATION_WINDOW_KIND,
    EXPECTED_MEDIA,
    GROQ_ENDPOINT,
    RETEST_WINDOW_KIND,
    SLOTS,
    TEXT_MODEL,
    TOTAL_RESERVE,
    VISION_MODEL,
    VISION_RESERVE,
    WINDOW_KIND,
    MultiframeVideoGuard,
)

django.setup()

from apps.ai.errors import AIError, ErrorCode
from apps.ai.groq_adapter import GroqChatCompletionsAdapter, GroqConfig, GroqHttpsTransport, GroqTransportResponse
from apps.ai.live_generator import _schema, parse_live_plan
from apps.ai.live_runtime import OpenAIHttpsTransport
from apps.ai.openai_adapter import LiveInput
from apps.ai.providers import Feature, RequestControl
from apps.ai.video_services import _SYNTHESIS_INSTRUCTIONS
from apps.ai.video_vision import GroqVisionAdapter, VisionConfig, vision_request


class MultiframeVideoGuardTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.now = self.uptime = 200
        self.config = {"run_id": "guard-offline", "mode": "fake", "deadline": None,
                       "_clock": lambda: (self.now, self.uptime)}
        self.frames = {f"F{index + 1}": (timestamp, b"\xff\xd8" + bytes([index]) + b"\xff\xd9")
                       for index, timestamp in enumerate((0, 3000, 4800))}
        frame_patch = patch("ai_video_multiframe_live_guard.FRAMES", {
            ref: (timestamp, sha256(image).hexdigest()) for ref, (timestamp, image) in self.frames.items()
        })
        frame_patch.start()
        self.addCleanup(frame_patch.stop)
        self.guard = MultiframeVideoGuard.create(self.directory, **self.config)
        self.transport = GroqHttpsTransport("offline-placeholder-key")
        self.vision = GroqVisionAdapter(config=VisionConfig(enabled=True), transport=self.transport)
        self.text = GroqChatCompletionsAdapter(config=GroqConfig(enabled=True), transport=self.transport)
        self.calls = []

    def receipt(self, slot):
        return json.loads((self.directory / f"provider-response-{slot}.json").read_text(encoding="utf-8"))

    def advance(self, seconds=61):
        self.now += seconds
        self.uptime += seconds

    def vision_input(self, ref, *, image=None, timestamp=None):
        current_timestamp, current_image = self.frames[ref]
        return vision_request(frame_id=ref, timestamp_ms=current_timestamp if timestamp is None else timestamp,
                              jpeg_bytes=current_image if image is None else image)

    def vision_dispatch(self, ref):
        return self.vision.generate(self.vision_input(ref), RequestControl())

    def synthesis_data(self, **edits):
        return {"frames": {ref: timestamp for ref, (timestamp, _) in self.frames.items()},
                "media": EXPECTED_MEDIA,
                "observations": [["GRAPHICS", "OBSERVED", ref, "Hình vuông bên phải."] for ref in ("F2", "F3")],
                "approved": [["F1", "Có thể dùng cắt thẳng."]],
                "requirements": "Dựng đúng một video 640×360.", "count": 1, "deadline": None, **edits}

    def dropped(self):
        return {"category": "GRAPHICS", "certainty": "OBSERVED", "description": "Hình vuông bên phải.",
                "frame_ids": ["F1"]}

    def text_dispatch(self, data):
        return self.text.generate(LiveInput(
            feature=Feature.TASK_PLAN, data=data, schema=_schema(1),
            schema_name="hustlytasker_video_task_plan_v1", instructions=_SYNTHESIS_INSTRUCTIONS,
            validate=lambda raw: parse_live_plan(raw, count=1, deadline=None),
        ), RequestControl())

    def fake_post(self, transport, *, url, body, **kwargs):
        self.assertEqual(url, GROQ_ENDPOINT)
        wire = json.loads(body)
        self.assertIs(wire["response_format"]["json_schema"]["strict"], True)
        model = wire["model"]
        self.calls.append(model)
        if model == VISION_MODEL:
            content = json.loads(wire["messages"][1]["content"][0]["text"])
            content["observations"] = [
                {"category": "GRAPHICS", "certainty": "OBSERVED", "description": "Hình vuông bên phải."},
                {"category": "PRODUCTION", "certainty": "INFERRED", "description": "Có thể dùng cắt thẳng."},
                {"category": "TRANSITIONS", "certainty": "OBSERVED", "description": "Nền chuyển động theo chiều dọc."},
            ]
            usage = {"prompt_tokens": 908, "completion_tokens": 355, "total_tokens": 1263}
        else:
            content = {"tasks": [{"title": "Dựng intro", "description": "Giữ nền xanh.", "priority": "MEDIUM",
                                  "estimated_hours": 3.25}], "assumptions": [], "warnings": []}
            usage = {"prompt_tokens": 400, "completion_tokens": 80, "total_tokens": 480,
                     "completion_tokens_details": {"reasoning_tokens": 8},
                     "prompt_tokens_details": {"cached_tokens": 5}}
        return GroqTransportResponse(200, json.dumps({
            "object": "chat.completion", "model": model, "usage": usage,
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": json.dumps(content, ensure_ascii=False),
            }}],
        }).encode("utf-8"))

    def three_frames(self):
        for frame in self.frames:
            self.vision_dispatch(frame)
            self.advance()

    def continuation_guard(self, label):
        directory = self.directory / label
        directory.mkdir()
        return MultiframeVideoGuard.create(directory, **self.config, continuation_window=True)

    def reconciled_content(self, **changes):
        return {"feature": "video_analysis", "status": "RECONCILED", "usage_status": "REPORTED",
                "provider": "groq", "model": VISION_MODEL, "error_code": "INVALID_PROVIDER_RESPONSE",
                "billed_cost": None, "accounted_amount": 0, "input_tokens": 908, "output_tokens": 355,
                "input_token_limit": 4096, "output_token_limit": 512, **changes}

    def content_failures(self, failed_frames):
        def post(transport, *, body, **kwargs):
            response = self.fake_post(transport, body=body, **kwargs)
            wire = json.loads(body)
            if wire["model"] != VISION_MODEL:
                return response
            ref = json.loads(wire["messages"][1]["content"][0]["text"])["frame_id"]
            if ref not in failed_frames:
                return response
            envelope = json.loads(response.body)
            message = envelope["choices"][0]["message"]
            data = json.loads(message["content"])
            if ref == "F3":
                data["observations"][0]["description"] = ""
            else:
                data["observations"] = []
            message["content"] = json.dumps(data)
            return GroqTransportResponse(200, json.dumps(envelope).encode())

        return post

    def test_continuation_allows_distinct_slots_only_after_reconciling_content_failure(self):
        for missing in (("F1",), ("F2",), ("F3",), ("F1", "F3")):
            with self.subTest(missing=missing):
                guard = self.continuation_guard("minus-" + "-".join(missing))
                observed = [ref for ref in self.frames if ref not in missing]
                data = self.synthesis_data(frames={ref: self.frames[ref][0] for ref in observed}, approved=[],
                                           observations=[["GRAPHICS", "OBSERVED", ref, "Hình vuông bên phải."]
                                                         for ref in observed])
                with guard.guarded_transport(fake_post=self.content_failures(missing)):
                    for ref in self.frames:
                        if ref not in missing:
                            self.vision_dispatch(ref)
                        else:
                            with self.assertRaises(AIError):
                                self.vision_dispatch(ref)
                            with self.assertRaises(GuardDenied):
                                guard.record_accounted_content_failure(ref, self.reconciled_content(status="UNKNOWN"))
                            with self.assertRaises(GuardDenied):
                                guard.record_accounted_content_failure(ref, self.reconciled_content(output_tokens=356))
                            guard.record_accounted_content_failure(ref, self.reconciled_content())
                            with self.assertRaises(AIError):
                                self.vision_dispatch(ref)
                        self.advance()
                    with self.assertRaises(GuardDenied):
                        guard.authorize_synthesis(data, accept_partial=False)
                    guard.authorize_synthesis(data, accept_partial=True)
                    self.text_dispatch(data)
                    with self.assertRaises(AIError):
                        self.text_dispatch(data)
                result = guard.snapshot()
                self.assertEqual(result["window_kind"], CONTINUATION_WINDOW_KIND)
                self.assertEqual([row["slot"] for row in result["attempts"]], ["F1", "F2", "F3", "text"])
                self.assertEqual([row["slot"] for row in result["attempts"] if row["state"] == "failed"], list(missing))
                self.assertEqual(result["reserved_tokens"], TOTAL_RESERVE)

    def test_all_content_failures_allow_no_synthesis(self):
        guard = self.continuation_guard("no-observations")
        with guard.guarded_transport(fake_post=self.content_failures(tuple(self.frames))):
            for ref in self.frames:
                with self.assertRaises(AIError):
                    self.vision_dispatch(ref)
                guard.record_accounted_content_failure(ref, self.reconciled_content())
                self.advance()
            data = self.synthesis_data(frames={"F1": 0}, approved=[], observations=[
                ["GRAPHICS", "OBSERVED", "F1", "Hình vuông bên phải."]])
            with self.assertRaises(GuardDenied):
                guard.authorize_synthesis(data, accept_partial=True)
            with self.assertRaises(AIError):
                self.text_dispatch(data)
        self.assertEqual(guard.snapshot()["attempt_count"], 3)
        self.assertEqual(guard.snapshot()["reserved_tokens"], 3 * VISION_RESERVE)

    def test_terminal_failures_cannot_reopen_a_continuation_window(self):
        for problem in ("timeout", "auth", "429", "usage", "wrong-identity", "refusal"):
            with self.subTest(problem=problem):
                guard = self.continuation_guard(problem)

                def post(transport, **kwargs):
                    result = self.fake_post(transport, **kwargs)
                    if problem == "timeout":
                        raise TimeoutError()
                    if problem == "auth":
                        return GroqTransportResponse(401, b"{}")
                    if problem == "429":
                        return GroqTransportResponse(429, b"{}", "61")
                    envelope = json.loads(result.body)
                    message = envelope["choices"][0]["message"]
                    if problem == "usage":
                        envelope["usage"]["total_tokens"] += 1
                    elif problem == "wrong-identity":
                        data = json.loads(message["content"])
                        data["frame_id"] = "F2"
                        data["observations"] = []
                        message["content"] = json.dumps(data)
                    elif problem == "refusal":
                        message["refusal"] = "Nội dung bị từ chối."
                    return GroqTransportResponse(200, json.dumps(envelope).encode())

                with guard.guarded_transport(fake_post=post):
                    with self.assertRaises(AIError):
                        self.vision_dispatch("F1")
                    with self.assertRaises(GuardDenied):
                        guard.record_accounted_content_failure("F1", self.reconciled_content())
                    self.advance()
                    with self.assertRaises(AIError):
                        self.vision_dispatch("F2")
                self.assertEqual(guard.snapshot()["attempt_count"], 1)

    def test_four_attempts_in_order_preserve_usage_and_deny_fifth(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            self.three_frames()
            data = self.synthesis_data()
            self.guard.authorize_synthesis(data, dropped=self.dropped())
            self.text_dispatch(data)
            self.advance()
            with self.assertRaises(AIError):
                self.text_dispatch(data)
        self.guard.seal()
        snapshot = self.guard.snapshot()
        self.assertEqual(self.calls, [VISION_MODEL, VISION_MODEL, VISION_MODEL, TEXT_MODEL])
        self.assertEqual(snapshot["window_kind"], WINDOW_KIND)
        self.assertEqual(snapshot["attempt_count"], 4)
        self.assertEqual(snapshot["reserved_tokens"], TOTAL_RESERVE)
        self.assertEqual(tuple(row["slot"] for row in snapshot["attempts"]), SLOTS)
        self.assertTrue(all(row["state"] == "validated" for row in snapshot["attempts"]))
        vision, text = self.receipt("F3"), self.receipt("text")
        self.assertEqual(vision["timestamp_ms"], 4800)
        self.assertEqual(vision["response"]["usage"]["prompt_tokens"], 908)
        self.assertEqual(text["response"]["usage"]["completion_tokens_details"], {"reasoning_tokens": 8})
        self.assertEqual(snapshot["attempts"][-1]["cached_tokens"], 5)

    def test_wrong_image_time_order_and_early_synthesis_do_not_dispatch(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            invalid = (self.vision_input("F2"), self.vision_input("F1", timestamp=50),
                       self.vision_input("F1", image=self.frames["F2"][1]))
            for request in invalid:
                with self.assertRaises(AIError):
                    self.vision.generate(request, RequestControl())
            with self.assertRaises(AIError):
                self.text_dispatch(self.synthesis_data())
        self.assertEqual(self.calls, [])
        self.assertEqual(self.guard.snapshot()["attempt_count"], 0)

    def test_both_clocks_and_exclusive_window_survive_reopen(self):
        with self.guard.guarded_transport(fake_post=self.fake_post):
            self.vision_dispatch("F1")
        with self.assertRaises(FileExistsError):
            MultiframeVideoGuard.create(self.directory, **self.config)
        with self.assertRaises(GuardDenied):
            MultiframeVideoGuard.open(self.directory, **{**self.config, "run_id": "wrong"})
        reopened = MultiframeVideoGuard.open(self.directory, **self.config)
        with reopened.guarded_transport(fake_post=self.fake_post):
            self.now += 90
            self.uptime += 60
            with self.assertRaises(AIError):
                self.vision_dispatch("F2")
            self.uptime += 1
            with self.assertRaises(AIError):
                self.vision_dispatch("F1")
            self.vision_dispatch("F2")
            self.now += 60
            self.uptime += 61
            with self.assertRaises(AIError):
                self.vision_dispatch("F3")
        self.assertEqual(self.calls, [VISION_MODEL, VISION_MODEL])

    def test_concurrent_claims_and_unknown_attempt_fail_closed(self):
        reopened = MultiframeVideoGuard.open(self.directory, **self.config)
        start = threading.Barrier(2, timeout=5)

        def claim(guard):
            start.wait()
            try:
                return guard._claim(("F1", VISION_MODEL, 0, VISION_RESERVE, None))
            except GuardDenied:
                return "denied"

        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertCountEqual(list(pool.map(claim, (self.guard, reopened))), ["F1", "denied"])
        self.advance()
        with reopened.guarded_transport(fake_post=self.fake_post), self.assertRaises(AIError):
            self.vision_dispatch("F2")
        self.assertEqual(reopened.snapshot()["attempts"][0]["state"], "claimed")
        self.assertEqual(self.calls, [])

    def test_review_hard_binds_normalized_observations_approved_suggestion_and_requirements(self):
        data = self.synthesis_data()
        with self.assertRaises(GuardDenied):
            self.guard.authorize_synthesis(data, dropped=self.dropped())
        with self.guard.guarded_transport(fake_post=self.fake_post):
            self.three_frames()
            with self.assertRaises(AIError):
                self.text_dispatch(data)
            for changed in (
                self.synthesis_data(approved=[["F2", "Nền chuyển động theo chiều dọc."]]),
                self.synthesis_data(observations=[["TRANSITIONS", "OBSERVED", "F2", "Nền chuyển động theo chiều dọc."]]),
                self.synthesis_data(observations=[["GRAPHICS", "OBSERVED", "F1", "Hình vuông bên phải."]]),
                self.synthesis_data(requirements="Authorization: Bearer offline-placeholder-key"),
            ):
                with self.assertRaises(GuardDenied):
                    self.guard.authorize_synthesis(changed, dropped=self.dropped())
            self.guard.authorize_synthesis(data, dropped=self.dropped())
            with self.assertRaises(GuardDenied):
                self.guard.authorize_synthesis(data, dropped=self.dropped())
            with self.assertRaises(AIError):
                self.text_dispatch(self.synthesis_data(requirements="Một yêu cầu khác."))
            self.text_dispatch(data)
        self.assertEqual(self.calls[-1], TEXT_MODEL)
        self.assertEqual(len(self.calls), 4)

    def test_changed_strict_schema_and_openai_transport_cannot_dispatch(self):
        original = GroqVisionAdapter._encode

        def modified(adapter, request):
            wire = json.loads(original(adapter, request))
            wire["response_format"]["json_schema"]["schema"]["additionalProperties"] = True
            return json.dumps(wire, ensure_ascii=False).encode("utf-8")

        with self.guard.guarded_transport(fake_post=self.fake_post), patch.object(GroqVisionAdapter, "_encode", modified):
            with self.assertRaises(AIError):
                self.vision_dispatch("F1")
            with self.assertRaises(GuardDenied):
                OpenAIHttpsTransport.post(None)
            with self.assertRaises(GuardDenied):
                self.transport.post(url=GROQ_ENDPOINT, body=b"{}", timeout_seconds=2,
                                    max_response_bytes=1000, control=RequestControl())
        self.assertEqual(self.calls, [])

    def test_timeout_consumes_one_and_seals_without_retry(self):
        def timeout(*args, **kwargs):
            self.calls.append(VISION_MODEL)
            raise TimeoutError

        with self.guard.guarded_transport(fake_post=timeout):
            with self.assertRaises(AIError) as caught:
                self.vision_dispatch("F1")
            self.assertEqual(caught.exception.code, ErrorCode.PROVIDER_TIMEOUT)
            self.advance()
            with self.assertRaises(AIError):
                self.vision_dispatch("F2")
        self.assertEqual(self.guard.snapshot()["sealed_reason"], "provider_attempt_failed")
        self.assertEqual(self.receipt("F1")["capture_status"], "body_unavailable")
        self.assertEqual(self.calls, [VISION_MODEL])

    def test_429_records_status_and_blocks_continuation(self):
        def rate_limited(*args, **kwargs):
            self.calls.append(VISION_MODEL)
            return GroqTransportResponse(429, b"", "70")

        with self.guard.guarded_transport(fake_post=rate_limited):
            with self.assertRaises(AIError) as caught:
                self.vision_dispatch("F1")
            self.assertEqual(caught.exception.code, ErrorCode.RATE_LIMITED)
            with self.assertRaises(AIError):
                self.vision_dispatch("F2")
        self.assertEqual(self.receipt("F1")["http_status"], 429)
        self.assertEqual(self.calls, [VISION_MODEL])

    def test_invalid_model_response_is_captured_without_secrets_and_fails_closed(self):
        envelope = {"object": "chat.completion", "model": VISION_MODEL,
                    "headers": {"authorization": "Bearer offline-placeholder-key"},
                    "usage": {"prompt_tokens": 908, "completion_tokens": 355, "total_tokens": 1263},
                    "choices": [{"index": 0, "finish_reason": "stop", "message": {
                        "role": "assistant", "content": "invalid JSON with offline-placeholder-key",
                    }}]}
        bad_response = GroqTransportResponse(200, json.dumps(envelope).encode("utf-8"))
        with self.guard.guarded_transport(fake_post=lambda *a, **k: bad_response), self.assertRaises(AIError):
            self.vision_dispatch("F1")
        captured = self.receipt("F1")
        self.assertNotIn("offline-placeholder-key", json.dumps(captured))
        self.assertNotIn("headers", captured["response"])
        self.assertEqual(captured["response"]["usage"]["prompt_tokens"], 908)
        self.assertIn("[redacted]", captured["response"]["choices"][0]["message"]["content"])
        self.assertEqual(self.guard.snapshot()["attempts"][0]["state"], "failed")

    def test_partial_window_permits_only_one_explicit_reviewed_text_after_invalid_f3(self):
        partial_dir = self.directory / "partial"
        partial_dir.mkdir()
        guard = MultiframeVideoGuard.create(partial_dir, **self.config, partial_window=True)

        def reject_f3(transport, **kwargs):
            result = self.fake_post(transport, **kwargs)
            wire = json.loads(kwargs["body"])
            if wire["model"] == VISION_MODEL and '"F3"' in wire["messages"][1]["content"][0]["text"]:
                envelope = json.loads(result.body)
                raw = envelope["choices"][0]["message"]
                frame = json.loads(raw["content"])
                frame["observations"][0]["description"] = ""
                raw["content"] = json.dumps(frame)
                return GroqTransportResponse(200, json.dumps(envelope).encode())
            return result

        kept = self.synthesis_data(frames={"F1": 0}, approved=[], observations=[[
            "GRAPHICS", "OBSERVED", "F1", "Hình vuông bên phải.",
        ]])
        with guard.guarded_transport(fake_post=reject_f3):
            self.vision_dispatch("F1")
            self.advance()
            self.vision_dispatch("F2")
            self.advance()
            with self.assertRaises(AIError):
                self.vision_dispatch("F3")
            self.advance()
            with self.assertRaises(AIError):
                self.vision_dispatch("F3")
            with self.assertRaises(GuardDenied):
                guard.authorize_synthesis(kept)
            with self.assertRaises(GuardDenied):
                guard.authorize_synthesis({**kept, "frames": {"F1": 0, "F3": 4800}}, accept_partial=True)
            with self.assertRaises(AIError):
                self.text_dispatch(kept)
            guard.authorize_synthesis(kept, accept_partial=True)
            self.text_dispatch(kept)
            self.advance()
            with self.assertRaises(AIError):
                self.text_dispatch(kept)
        self.assertEqual(self.calls, [VISION_MODEL, VISION_MODEL, VISION_MODEL, TEXT_MODEL])
        self.assertEqual(guard.snapshot()["window_kind"], RETEST_WINDOW_KIND)
        self.assertEqual(guard.snapshot()["reserved_tokens"], TOTAL_RESERVE)
        self.assertEqual([row["state"] for row in guard.snapshot()["attempts"]],
                         ["validated", "validated", "failed", "validated"])

    def test_partial_ledger_blocks_invalid_accounting_and_stays_closed_after_finish(self):
        partial_dir = self.directory / "sealed"
        partial_dir.mkdir()
        guard = MultiframeVideoGuard.create(partial_dir, **self.config, partial_window=True)
        kept = self.synthesis_data(frames={"F1": 0}, approved=[], observations=[[
            "GRAPHICS", "OBSERVED", "F1", "Hình vuông bên phải.",
        ]])

        def bad_usage(transport, **kwargs):
            result = self.fake_post(transport, **kwargs)
            if len(self.calls) == 2:
                envelope = json.loads(result.body)
                envelope["usage"]["total_tokens"] = 1264
                return GroqTransportResponse(200, json.dumps(envelope).encode())
            return result

        with guard.guarded_transport(fake_post=bad_usage):
            self.vision_dispatch("F1")
            self.advance()
            with self.assertRaises(AIError):
                self.vision_dispatch("F2")
            with self.assertRaises(GuardDenied):
                guard.authorize_synthesis(kept, accept_partial=True)

        guard.seal("workflow_failed")
        self.assertEqual(guard.snapshot()["sealed_reason"], "workflow_failed")
        self.assertEqual(guard.snapshot()["attempts"][1]["error_code"], "INVALID_PROVIDER_RESPONSE")


if __name__ == "__main__":
    unittest.main()
