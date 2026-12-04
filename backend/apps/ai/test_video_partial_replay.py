"""Replay sanitized synthetic completions through Django with no provider egress."""

import json
from contextlib import contextmanager
from copy import deepcopy
from datetime import timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from time import time
from unittest.mock import patch
from uuid import uuid4

from django.apps import apps
from django.core.cache import cache
from django.db import DatabaseError
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APITestCase

from apps.tasks.models import Task, TaskAssignment

from . import governance
from .groq_adapter import GROQ_MODEL, GroqChatCompletionsAdapter, GroqConfig, GroqTransportResponse
from .models import AiDispatch, AiDispatchReservation, AiProposal, AiVideoAnalysis
from .test_groq_integration import SETTINGS
from .test_video_api import VideoData
from .video_media import PreparedVideo, VideoFrame
from .video_services import _synthesis_request
from .video_vision import VISION_MODEL


REPLAY = json.loads((Path(__file__).parent / "testdata/groq_video_multiframe_replay.json").read_text(encoding="utf-8"))
EMPTY_FIRST_FRAME = json.loads((Path(__file__).parent / "testdata/groq_video_empty_first_frame.json").read_text(encoding="utf-8"))
TIMESTAMPS = {"F1": 0, "F2": 3000, "F3": 4800}
USAGE = {"F1": (880, 279), "F2": (883, 169), "F3": (883, 43), "text": (726, 220)}
FINDING_F2 = {
    "category": "GRAPHICS",
    "certainty": "OBSERVED",
    "description": "Ba thanh màu san hô cao dần ở bên phải.",
}
FINDING_F3 = {
    "category": "GRAPHICS",
    "certainty": "OBSERVED",
    "description": "Hình vuông viền xanh ngọc và khối nhỏ ở giữa nằm bên phải.",
}
PHASE3B_CHECKSUMS = {
    "F1": "3006f1909d00f74234038b489da9dff8cf0f5cb89ad7525e97b2fe2d329c7305",
    "F2": "0a4377cebb86ef50c01c86d12e157b5e1aad0b6ad70c5ce86e0e5f05c9708005",
    "F3": "6c9710a73d9b4dda21b852efcdf534820680c52298a77984aead50dfa6ebe2af",
}
PHASE3B_BRIEF = "Dựng MP4 640×360 dài 6 giây, dùng cắt thẳng giữa ba mẫu tĩnh."
PHASE3B_DEADLINE = "2026-12-10T03:30:00Z"


@contextmanager
def pinned_frames(upload, *, max_frames):
    # The real 6,000 TPM preflight budgets one frame while this isolated replay
    # accommodates three by advancing the clock between established calls.
    assert upload.read() == b"synthetic video" and max_frames == 1
    yield PreparedVideo(
        {"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
        tuple(VideoFrame(ref, milliseconds, b"\xff\xd8\xff\xd9") for ref, milliseconds in TIMESTAMPS.items()),
    )


@override_settings(**SETTINGS, AI_VIDEO_ENABLED=True, AI_VIDEO_MAX_FRAMES=3,
                   AI_GROQ_TOKENS_PER_MINUTE=6000, AI_VISION_TOKENS_PER_MINUTE=6000)
class VideoPartialReplayTests(VideoData, APITestCase):
    def setUp(self):
        self.prepare_video_case()
        self.vision = deepcopy(REPLAY)
        self.vision_receipts = {}
        self.usage = dict(USAGE)
        self.decode.side_effect = pinned_frames
        self.send.side_effect = self.reported_completion
        self.elapsed = timedelta()
        self.pace_frames = True
        self.slots = []
        self.synthesis_wire = None
        self.draft_title = "Dựng intro theo khung F1"
        self.draft_description = "Giữ nét vàng dưới tiêu đề ở F1 và thêm phụ đề."
        self.draft_refs = ["O1"]
        self.draft_count = 1
        real_now = timezone.now
        self.enterContext(patch("apps.ai.governance.timezone.now", side_effect=lambda: real_now() + self.elapsed))
        self.addCleanup(self.openai_send.assert_not_called)

    def reported_completion(self, *, body, **_):
        wire = json.loads(body)
        self.assertIs(wire["response_format"]["json_schema"]["strict"], True)
        if wire["model"] == VISION_MODEL:
            frame, jpeg = wire["messages"][1]["content"]
            self.assertEqual(jpeg["image_url"]["url"], "data:image/jpeg;base64,/9j/2Q==")
            identity = json.loads(frame["text"])
            slot = identity["frame_id"]
            self.assertEqual(identity["timestamp_ms"], TIMESTAMPS[slot])
            content = self.vision[slot]
        else:
            slot = "text"
            self.assertEqual(wire["model"], GROQ_MODEL)
            self.synthesis_wire = json.loads(wire["messages"][1]["content"])
            self.synthesis_envelope = wire
            content = {"tasks": [{
                "title": self.draft_title,
                "description": self.draft_description,
                "priority": "MEDIUM", "estimated_hours": None, "completion_refs": self.draft_refs,
            } for _ in range(self.draft_count)], "assumptions": [], "warnings": []}
        self.slots.append(slot)
        if self.pace_frames:
            self.elapsed += timedelta(seconds=61)
        if slot in self.vision_receipts:
            receipt = self.vision_receipts[slot]
            return GroqTransportResponse(receipt["http_status"], json.dumps(receipt["response"]).encode())
        inputs, outputs = self.usage[slot]
        return GroqTransportResponse(200, json.dumps({
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": content if type(content) is str else json.dumps(content, ensure_ascii=False),
            }}],
            "usage": {"prompt_tokens": inputs, "completion_tokens": outputs, "total_tokens": inputs + outputs},
        }).encode())

    def upload_partial(self, *, key=None):
        response = self.upload(key=key)
        self.assertEqual((response.status_code, response.data.get("status")), (201, "PARTIAL"), response.data)
        return response.data

    def replay_empty_first_frame(self):
        self.vision["F1"] = deepcopy(EMPTY_FIRST_FRAME)
        self.usage["F1"] = (886, 21)

    def replay_phase3b_vision(self):
        directory = Path(__file__).parent / "testdata/groq_phase3b_vision"
        for frame, digest in PHASE3B_CHECKSUMS.items():
            raw_receipt = (directory / f"provider-response-{frame}.json").read_bytes()
            self.assertEqual(sha256(raw_receipt).hexdigest(), digest)
            receipt = json.loads(raw_receipt)
            self.assertEqual((receipt["run_id"], receipt["slot"], receipt["http_status"]),
                             ("c7b00b8caa804db69e5a4a8291e7916f", frame, 200))
            self.vision_receipts[frame] = receipt
        answer = self.upload()
        self.assertEqual((answer.status_code, answer.data["status"]), (201, "SUCCEEDED"))
        analysis = answer.data
        self.assertEqual(analysis["frames"], [{"id": frame, "timestamp_ms": at} for frame, at in TIMESTAMPS.items()])
        self.assertEqual(len(analysis["observations"]), 10)
        # This selection is made by the test manager. Keep the two inaccurate
        # F1 claims in the analysis, and exclude them only from the draft input.
        findings = analysis["observations"]
        self.assertIn("15% chiều rộng", findings[0]["description"])
        self.assertIn("phần dưới màu trắng", findings[2]["description"])
        self.assertNotIn("bên phải", " ".join(item["description"] for item in findings if item["frame_ids"] == ["F2"]))
        self.assertIn("hình vuông đặc", findings[7]["description"])
        selected = [findings[index] for index in (1, 3, 4, 5, 6, 7, 8, 9)]
        self.assertEqual(set(index for item in selected for index in item["frame_ids"]), set(TIMESTAMPS))
        self.draft_title = "Dựng intro từ ba khung mẫu"
        self.draft_description = "Dựng video theo các khung đã duyệt và cắt thẳng giữa ba mẫu tĩnh."
        return analysis, selected

    def test_phase3b_eight_observations_fit_and_confirm_once(self):
        analysis, selected = self.replay_phase3b_vision()
        self.draft_refs = ["O1", "O4", "O6", "MANAGER"]
        key = uuid4()
        changes = {"observations": selected, "requirements": PHASE3B_BRIEF, "target_deadline": PHASE3B_DEADLINE}
        draft = self.synth(analysis, key=key, **changes)
        self.assertEqual(draft.status_code, 201, draft.data)
        self.assertFalse(Task.objects.exists())
        self.assertEqual(self.synth(analysis, key=key, **changes).data, draft.data)
        wire = self.synthesis_wire
        self.assertEqual(wire["frames"], TIMESTAMPS)
        self.assertEqual(wire["requirements"], PHASE3B_BRIEF)
        self.assertEqual(wire["deadline"], PHASE3B_DEADLINE)
        self.assertEqual([item[3] for item in wire["observations"]], [item["description"] for item in selected])
        schema = self.synthesis_envelope["response_format"]["json_schema"]
        self.assertEqual(schema["name"], "hustlytasker_video_task_plan_v2")
        self.assertEqual(schema["schema"]["properties"]["tasks"]["items"]["properties"]["completion_refs"]["items"]["enum"],
                         [*(f"O{index}" for index in range(1, 9)), "MANAGER", "MEDIA"])
        self.assertEqual(self.synthesis_envelope["max_completion_tokens"], 1024)
        expected = deepcopy(draft.data["payload"])
        task_draft, = expected["tasks"]
        self.assertIsNone(task_draft["estimated_hours"])
        for frame, index in zip(TIMESTAMPS, (0, 3, 5), strict=True):
            self.assertIn(f"Khớp với quan sát {frame} «{selected[index]['description']}»", task_draft["description"])
        self.assertIn(PHASE3B_BRIEF, task_draft["description"])
        self.assertNotIn("15% chiều rộng", task_draft["description"])
        cache.clear()
        confirmation_key = uuid4()
        task_draft["estimated_hours"] = "3.25"
        self.assertEqual(self.confirm(draft.data, key=confirmation_key, payload=expected).status_code, 201)
        self.assertEqual(self.confirm(draft.data, key=confirmation_key, payload=expected).status_code, 200)
        task = Task.objects.get()
        detail_url = reverse("tasks:task-detail", kwargs={
            "profile_id": self.workspace.profile_id, "workspace_id": self.workspace.pk, "task_id": task.pk,
        })
        detail = self.client.get(detail_url)
        self.assertEqual((detail.status_code, detail.data["estimated_hours"]), (200, "3.25"))
        self.assertEqual((task.estimated_hours, task.status, task.parent_id), (Decimal("3.25"), "PENDING", None))
        self.assertFalse(TaskAssignment.objects.exists())
        for model in apps.get_models():
            if model._meta.model_name in ("project", "subtask"):
                self.assertFalse(model._default_manager.exists())
        dispatches = AiDispatch.objects.order_by("dispatched_at")
        self.assertEqual(list(dispatches.values_list("input_tokens", "output_tokens")),
                         [(893, 291), (896, 108), (896, 209), USAGE["text"]])
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertEqual(sum(row.input_token_limit + row.output_token_limit for row in dispatches), 18944)

    def test_phase3b_oversize_keeps_analysis_and_uses_actual_encoder_boundary(self):
        self.enterContext(patch("rest_framework.throttling.SimpleRateThrottle.timer",
                                staticmethod(lambda: time() + self.elapsed.total_seconds())))
        analysis, selected = self.replay_phase3b_vision()
        key = uuid4()
        holds = AiDispatchReservation.objects.count()
        small = [selected[index] for index in (0, 3, 5)]
        base = {"observations": small, "target_deadline": PHASE3B_DEADLINE, "task_count": 1, "requirements": PHASE3B_BRIEF}
        config = GroqConfig()
        request, _ = _synthesis_request(AiVideoAnalysis.objects.get(pk=analysis["id"]), base)
        body = GroqChatCompletionsAdapter(config=config)._encode(request)
        padding = config.max_input_tokens - 1024 - len(body)
        self.assertGreater(padding, 1)
        exact_brief = PHASE3B_BRIEF + " " + "z" * (padding - 1)
        for findings, brief in ((selected, "Yêu cầu " + "z" * 1100), (small, exact_brief + "z")):
            rejected = self.synth(analysis, key=key, **(base | {"observations": findings, "requirements": brief}))
            self.assertEqual((rejected.status_code, rejected.data["code"]), (400, "INPUT_TOO_LARGE"))
            self.assertEqual(self.client.get(self.video_url("detail", analysis_id=analysis["id"])).data, analysis)
            stored = AiVideoAnalysis.objects.get(pk=analysis["id"])
            self.assertEqual((stored.synthesis_key_digest, stored.synthesis_body_digest, stored.proposal_id), ("", "", None))
            self.assertEqual((self.slots, AiDispatch.objects.count(), AiDispatchReservation.objects.count()),
                             (list(TIMESTAMPS), 3, holds))
            self.assertFalse(AiProposal.objects.exists())
            self.assertFalse(Task.objects.exists())
        # A real manager can retry after the endpoint's rolling throttle window.
        self.elapsed += timedelta(seconds=61)
        self.draft_refs = ["O1", "O2", "O3"]
        draft = self.synth(analysis, key=key, **(base | {"requirements": exact_brief}))
        self.assertEqual(draft.status_code, 201, draft.data)
        self.assertEqual(self.synthesis_wire["requirements"], exact_brief)
        self.assertEqual(self.synthesis_wire["frames"], TIMESTAMPS)
        self.assertEqual(len(self.synthesis_wire["observations"]), 3)
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])

    @override_settings(AI_VIDEO_MAX_FRAMES=1)
    def test_four_tasks_for_one_video_task_are_reconciled_without_retry(self):
        @contextmanager
        def first_frame(upload, *, max_frames):
            with pinned_frames(upload, max_frames=max_frames) as video:
                yield PreparedVideo(video.metadata, video.frames[:1])

        self.decode.side_effect = first_frame
        self.draft_count = 4
        self.vision["F1"]["observations"] = [{
            "category": "GRAPHICS", "certainty": "OBSERVED",
            "description": "Hình vuông vàng ở bên phải.",
        }]
        response = self.upload()
        self.assertEqual(response.status_code, 201, response.data)
        analysis = response.data
        key = uuid4()
        first = self.synth(analysis, key=key, observations=[analysis["observations"][0]], task_count=1)
        self.assertEqual((first.status_code, first.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        self.assertEqual(self.synthesis_wire["count"], 1)
        prompt = self.synthesis_envelope["messages"][0]["content"]
        self.assertIn("Exact count/deadline; steps in desc.", prompt)
        second = self.synth(analysis, key=key, observations=[analysis["observations"][0]], task_count=1)
        self.assertEqual((second.status_code, second.data["code"]), (409, "ALREADY_DISPATCHED"))
        self.assertEqual(self.slots, ["F1", "text"])
        dispatch = AiDispatch.objects.get(feature="task_plan")
        self.assertEqual((dispatch.status, dispatch.usage_status), ("RECONCILED", "REPORTED"))
        self.assertEqual(dispatch.reservations.filter(status="SETTLED").count(), 3)
        self.assertFalse(AiProposal.objects.exists())
        self.assertFalse(Task.objects.exists())

    def test_live_empty_first_frame_keeps_later_successes_and_confirms_once(self):
        self.replay_empty_first_frame()
        self.vision["F3"]["observations"] = [FINDING_F3]
        self.draft_title = "Dựng khung kết theo mẫu F3"
        self.draft_description = "Dựng khung kết theo hình vuông viền xanh ngọc tại F3 và thêm phụ đề."
        upload_key = uuid4()
        analysis = self.upload_partial(key=upload_key)
        self.assertEqual(analysis["frames"], [{"id": "F2", "timestamp_ms": 3000}, {"id": "F3", "timestamp_ms": 4800}])
        self.assertEqual(analysis["partial"], {"expected_frames": 3})
        self.assertEqual(analysis["no_evidence_frames"], [{"id": "F1", "timestamp_ms": 0}])
        self.assertEqual(self.upload(key=upload_key).data, analysis)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        cache.clear()
        self.assertEqual(self.synth(analysis).status_code, 400)
        key = uuid4()
        draft = self.synth(analysis, key=key, accept_partial=True)
        self.assertEqual(draft.status_code, 201, draft.data)
        self.assertEqual(self.synthesis_wire["frames"], {"F3": 4800})
        self.assertEqual(self.synth(analysis, key=key, accept_partial=True).status_code, 200)
        cache.clear()
        payload = deepcopy(draft.data["payload"])
        payload["tasks"][0]["estimated_hours"] = "3.25"
        confirm_key = uuid4()
        self.assertEqual(self.confirm(draft.data, key=confirm_key, payload=payload).status_code, 201)
        self.assertEqual(self.confirm(draft.data, key=confirm_key, payload=payload).status_code, 200)
        self.assertEqual(Task.objects.get().estimated_hours, Decimal("3.25"))
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        dispatches = list(AiDispatch.objects.order_by("dispatched_at"))
        self.assertEqual([(row.status, row.usage_status) for row in dispatches],
                         [("SUCCEEDED", "REPORTED")] * 4)
        self.assertEqual((dispatches[0].input_tokens, dispatches[0].output_tokens), (886, 21))
        self.assertEqual(sum(row.input_token_limit + row.output_token_limit for row in dispatches), 18944)

    def test_middle_blank_description_keeps_before_and_after_frames(self):
        self.vision["F2"]["observations"] = deepcopy(self.vision["F3"]["observations"])
        self.vision["F3"]["observations"] = [FINDING_F3]
        analysis = self.upload_partial()
        self.assertEqual([frame["id"] for frame in analysis["frames"]], ["F1", "F3"])
        self.assertEqual(analysis["partial"]["failed_frame"]["id"], "F2")
        self.assertEqual({tuple(item["frame_ids"]) for item in analysis["observations"]}, {("F1",), ("F3",)})
        self.assertEqual(self.slots, list(TIMESTAMPS))

    def test_recorded_blank_observation_keeps_other_valid_rows_in_its_frame(self):
        self.vision["F3"]["observations"].append(FINDING_F3)
        key = uuid4()
        result = self.upload_partial(key=key)
        self.assertEqual(result["frames"], [
            {"id": ref, "timestamp_ms": timestamp} for ref, timestamp in TIMESTAMPS.items()
        ])
        self.assertEqual(result["partial"], {"expected_frames": 3, "frame_warnings": [{
            "id": "F3", "timestamp_ms": 4800, "error_code": "INVALID_OBSERVATION_DESCRIPTION",
        }]})
        f3, = [row for row in result["observations"] if row["frame_ids"] == ["F3"]]
        self.assertEqual(f3, {**FINDING_F3, "frame_ids": ["F3"]})
        self.assertEqual(self.upload(key=key).data, result)
        self.assertEqual(self.synth(result).status_code, 400)
        cache.clear()
        self.draft_title = "Tạo bố cục của khung F3"
        self.draft_description = "Dựng hình vuông viền xanh ngọc tại F3 và thêm phụ đề."
        draft = self.synth(result, observations=[f3], accept_partial=True)
        self.assertEqual(draft.status_code, 201, draft.data)
        self.assertEqual(self.synthesis_wire["observations"], [[
            FINDING_F3["category"], FINDING_F3["certainty"], "F3", FINDING_F3["description"],
        ]])
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertEqual(AiDispatch.objects.filter(status="SUCCEEDED", usage_status="REPORTED").count(), 4)

    def test_blank_rows_do_not_salvage_a_frame_with_unsafe_content(self):
        self.vision["F2"]["observations"] = [self.vision["F3"]["observations"][0], FINDING_F2, {
            **FINDING_F2, "description": "data:image/png;base64,bad",
        }]
        result = self.upload_partial()
        self.assertEqual(result["frames"], [{"id": "F1", "timestamp_ms": 0}])
        self.assertEqual(result["partial"]["failed_frame"]["id"], "F2")
        self.assertNotIn("frame_warnings", result["partial"])
        self.assertEqual(self.slots, ["F1", "F2"])

    def test_multiple_failures_preserve_order_and_one_valid_frame(self):
        self.vision["F1"]["observations"] = deepcopy(self.vision["F3"]["observations"])
        self.vision["F2"]["observations"] = [FINDING_F2]
        analysis = self.upload_partial()
        self.assertEqual(analysis["frames"], [{"id": "F2", "timestamp_ms": 3000}])
        self.assertEqual(analysis["partial"], {"expected_frames": 3, "failed_frame": {
            "id": "F1", "timestamp_ms": 0, "error_code": "INVALID_PROVIDER_RESPONSE",
        }, "failed_frames": [
            {"id": "F1", "timestamp_ms": 0, "error_code": "INVALID_PROVIDER_RESPONSE"},
            {"id": "F3", "timestamp_ms": 4800, "error_code": "INVALID_PROVIDER_RESPONSE"},
        ]})
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(AiDispatch.objects.filter(status="RECONCILED").count(), 2)

    def test_replay_preserves_valid_frames_and_all_three_dispatches(self):
        key = uuid4()
        analysis = self.upload_partial(key=key)
        self.assertEqual(analysis["partial"], {"expected_frames": 3, "failed_frame": {
            "id": "F3", "timestamp_ms": 4800, "error_code": "INVALID_PROVIDER_RESPONSE",
        }})
        self.assertEqual(analysis["frames"], [{"id": "F1", "timestamp_ms": 0}, {"id": "F2", "timestamp_ms": 3000}])
        self.assertEqual({tuple(row["frame_ids"]) for row in analysis["observations"]}, {("F1",), ("F2",)})
        self.assertTrue(all(row["certainty"] == "UNKNOWN" for row in analysis["observations"] if row["frame_ids"] == ["F2"]))
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=analysis["id"])).data, analysis)
        replay = self.upload(key=key)
        self.assertEqual((replay.status_code, replay.data), (200, analysis))
        self.assertEqual(self.decode.call_count, 1)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(AiVideoAnalysis.objects.get().status, AiVideoAnalysis.Status.SUCCEEDED)
        dispatches = list(AiDispatch.objects.order_by("dispatched_at"))
        self.assertEqual([(row.input_tokens, row.output_tokens) for row in dispatches], [USAGE[slot] for slot in TIMESTAMPS])
        self.assertEqual([row.status for row in dispatches], ["SUCCEEDED", "SUCCEEDED", "RECONCILED"])
        self.assertEqual(dispatches[-1].error_code, "INVALID_PROVIDER_RESPONSE")
        self.assertEqual(sum(row.input_token_limit + row.output_token_limit for row in dispatches), 13824)
        self.assertTrue(all(row.billed_cost is None for row in dispatches))
        self.assertFalse(AiProposal.objects.exists())

    def test_partial_synthesis_requires_consent_and_cites_only_selected_grounding(self):
        analysis = self.upload_partial()
        observations = analysis["observations"]
        f1 = next(row for row in observations if row["certainty"] == "OBSERVED" and "Vạch kẻ ngang" in row["description"])
        f2 = next(row for row in observations if row["frame_ids"] == ["F2"])
        cache.clear()
        missing = self.synth(analysis, observations=[f1])
        self.assertEqual((missing.status_code, set(missing.data["fields"])), (400, {"accept_partial"}))
        self.assertEqual(self.synth(analysis, accept_partial="true", observations=[f1]).status_code, 400)
        self.assertEqual(self.synth(analysis, accept_partial=True, observations=[f2]).status_code, 400)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        cache.clear()
        key = uuid4()
        invalid = self.synth(analysis, accept_partial=True, observations=[{**f1, "frame_ids": ["F3"]}])
        self.assertEqual(invalid.status_code, 400)
        accepted = self.synth(analysis, key=key, accept_partial=True, observations=[f1, f2])
        self.assertEqual(accepted.status_code, 201, accepted.data)
        self.assertEqual(self.synth(analysis, key=key, accept_partial=True, observations=[f1, f2]).data, accepted.data)
        cache.clear()
        self.assertEqual(self.synth(analysis, key=key, accept_partial=True, observations=[f1]).status_code, 409)
        self.assertEqual(self.synthesis_wire["frames"], {"F1": 0})
        self.assertEqual(self.synthesis_wire["observations"], [[f1["category"], "OBSERVED", "F1", f1["description"]]])
        self.assertNotIn("accept_partial", self.synthesis_wire)
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertFalse(Task.objects.exists())
        self.assertEqual(sum(row.input_token_limit + row.output_token_limit for row in AiDispatch.objects.all()), 18944)
        self.assertEqual(AiProposal.objects.count(), 1)
        payload = deepcopy(accepted.data["payload"])
        payload["tasks"][0]["estimated_hours"] = "3.25"
        confirm_key = uuid4()
        self.assertEqual(self.confirm(accepted.data, key=confirm_key, payload=payload).status_code, 201)
        self.assertEqual(self.confirm(accepted.data, key=confirm_key, payload=payload).status_code, 200)
        task = Task.objects.get()
        self.assertEqual(task.estimated_hours, Decimal("3.25"))
        self.assertEqual(self.client.get(self.task_url(task.pk)).data["estimated_hours"], "3.25")
        self.assertIsNone(task.parent_id)
        self.assertFalse(TaskAssignment.objects.exists())
        self.assertEqual(self.send.call_count, 4)

    def test_partial_draft_cannot_turn_unknown_frame_into_requirement(self):
        self.draft_description += " Bắt buộc dùng biểu đồ ở F2."
        analysis = self.upload_partial()
        f1 = next(row for row in analysis["observations"] if row["certainty"] == "OBSERVED")
        draft = self.synth(analysis, accept_partial=True, observations=[f1])
        self.assertEqual((draft.status_code, draft.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        self.assertEqual(self.synthesis_wire["frames"], {"F1": 0})
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertFalse(AiProposal.objects.exists())

    def test_weak_only_partial_keeps_visible_findings_without_proposal(self):
        self.vision["F1"]["observations"] = self.vision["F2"]["observations"]
        response = self.upload()
        self.assertEqual((response.status_code, response.data["status"]), (201, "NO_EVIDENCE"))
        analysis = response.data
        self.assertEqual(analysis["partial"]["failed_frame"]["id"], "F3")
        self.assertTrue(analysis["observations"])
        self.assertEqual({row["certainty"] for row in analysis["observations"]}, {"UNKNOWN"})
        self.assertEqual(self.synth(analysis, accept_partial=True).status_code, 400)
        self.assertFalse(AiProposal.objects.exists())
        self.assertEqual(self.slots, list(TIMESTAMPS))

    def test_local_quota_denial_keeps_prior_frame_without_more_dispatches(self):
        self.pace_frames = False
        analysis = self.upload_partial()
        self.assertEqual(analysis["frames"], [{"id": "F1", "timestamp_ms": 0}])
        self.assertEqual(analysis["partial"], {"expected_frames": 3, "failed_frame": {
            "id": "F2", "timestamp_ms": 3000, "error_code": "RATE_LIMITED",
        }})
        self.assertEqual(self.slots, ["F1"])
        self.assertEqual(AiDispatch.objects.count(), 1)
        self.assertFalse(AiProposal.objects.exists())

    def test_all_bad_frames_settle_once_each_and_never_create_proposal(self):
        self.vision["F1"]["observations"] = deepcopy(self.vision["F3"]["observations"])
        self.vision["F2"]["observations"] = deepcopy(self.vision["F3"]["observations"])
        key = uuid4()
        upload = self.upload(key=key)
        self.assertEqual((upload.status_code, upload.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        replay = self.upload(key=key)
        self.assertEqual((replay.status_code, replay.data["status"], replay.data["observations"]), (200, "FAILED", []))
        self.assertNotIn("partial", replay.data)
        self.assertEqual(self.synth(replay.data, accept_partial=True).status_code, 409)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(AiDispatch.objects.filter(status="RECONCILED", usage_status="REPORTED").count(), 3)
        self.assertFalse(AiProposal.objects.exists())

    def test_all_empty_frames_are_scoped_and_never_synthesize_or_resend(self):
        self.replay_empty_first_frame()
        self.vision["F2"]["observations"] = self.vision["F3"]["observations"] = []
        key = uuid4()
        response = self.upload(key=key)
        self.assertEqual((response.status_code, response.data["status"]), (201, "NO_EVIDENCE"))
        result = response.data
        self.assertEqual((result["frames"], result["observations"]), ([], []))
        self.assertEqual(result["no_evidence_frames"], [
            {"id": ref, "timestamp_ms": timestamp} for ref, timestamp in TIMESTAMPS.items()
        ])
        self.assertEqual(result["partial"], {"expected_frames": 3})
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"])).data, result)
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"],
                                                       workspace=self.foreign_workspace)).status_code, 404)
        replay = self.upload(key=key)
        self.assertEqual((replay.status_code, replay.data), (200, result))
        self.assertEqual(self.synth(result, accept_partial=True).status_code, 400)
        self.assertFalse(AiProposal.objects.exists())
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(AiDispatch.objects.filter(status="SUCCEEDED", usage_status="REPORTED").count(), 3)
        self.elapsed += timedelta(hours=24)
        expired = self.client.get(self.video_url("detail", analysis_id=result["id"])).data
        self.assertEqual(expired["status"], "EXPIRED")
        self.assertNotIn("no_evidence_frames", expired)

    def test_keeps_one_observed_frame_when_the_other_two_have_no_evidence(self):
        self.replay_empty_first_frame()
        self.vision["F3"]["observations"] = []
        self.vision["F2"]["observations"] = [FINDING_F2]
        result = self.upload_partial()
        self.assertEqual(result["frames"], [{"id": "F2", "timestamp_ms": 3000}])
        self.assertEqual(result["no_evidence_frames"], [{"id": "F1", "timestamp_ms": 0}, {"id": "F3", "timestamp_ms": 4800}])
        self.assertEqual(result["partial"], {"expected_frames": 3})
        self.assertEqual(self.slots, list(TIMESTAMPS))

    def test_malformed_json_keeps_later_usable_frames_after_governance_settlement(self):
        self.vision["F1"] = '{"observations": [}'
        self.vision["F3"]["observations"] = [FINDING_F3]
        result = self.upload_partial()
        self.assertEqual(result["partial"]["failed_frame"]["id"], "F1")
        self.assertEqual([frame["id"] for frame in result["frames"]], ["F2", "F3"])
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(list(AiDispatch.objects.order_by("dispatched_at").values_list("status", flat=True)),
                         ["RECONCILED", "SUCCEEDED", "SUCCEEDED"])

    def test_security_invalid_json_even_with_known_usage_does_not_dispatch_later_frames(self):
        self.vision["F2"] = '{"description":"\x00"}'
        result = self.upload_partial()
        self.assertEqual(result["partial"]["failed_frame"]["id"], "F2")
        self.assertEqual(self.slots, ["F1", "F2"])

    def test_empty_first_frame_usage_still_blocks_the_next_inside_same_minute(self):
        self.replay_empty_first_frame()
        self.pace_frames = False
        upload = self.upload()
        self.assertEqual((upload.status_code, upload.data["status"]), (201, "NO_EVIDENCE"))
        self.assertEqual(upload.data["no_evidence_frames"], [{"id": "F1", "timestamp_ms": 0}])
        self.assertEqual(upload.data["partial"]["failed_frame"]["error_code"], "RATE_LIMITED")
        self.assertEqual(self.slots, ["F1"])
        self.assertEqual(AiDispatch.objects.get().status, "SUCCEEDED")
        self.assertFalse(AiProposal.objects.exists())

    def test_wrong_frame_identity_fails_closed_even_with_valid_usage(self):
        self.vision["F2"]["frame_id"] = "F1"
        analysis = self.upload_partial()
        self.assertEqual([frame["id"] for frame in analysis["frames"]], ["F1"])
        self.assertEqual(analysis["partial"]["failed_frame"]["id"], "F2")
        self.assertEqual(self.slots, ["F1", "F2"])
        self.assertEqual(AiDispatch.objects.filter(status="RECONCILED", usage_status="REPORTED").count(), 1)

    def assert_provider_status_stops_after_f2(self, status, expected):
        def terminal_f2(**kwargs):
            response = self.reported_completion(**kwargs)
            if self.slots[-1] == "F2":
                return GroqTransportResponse(status, b"")
            return response

        self.send.side_effect = terminal_f2
        analysis = self.upload_partial()
        self.assertEqual(analysis["partial"]["failed_frame"]["error_code"], expected)
        self.assertEqual(self.slots, ["F1", "F2"])

    def test_provider_timeout_stops_later_frames(self):
        self.assert_provider_status_stops_after_f2(408, "PROVIDER_TIMEOUT")

    def test_provider_authentication_error_stops_later_frames(self):
        self.assert_provider_status_stops_after_f2(401, "PROVIDER_UNAVAILABLE")

    def test_provider_rate_limit_stops_later_frames(self):
        self.assert_provider_status_stops_after_f2(429, "RATE_LIMITED")

    def test_invalid_usage_cannot_convert_empty_content_to_a_safe_skip(self):
        self.replay_empty_first_frame()

        def invalid_usage(**kwargs):
            response = self.reported_completion(**kwargs)
            body = json.loads(response.body)
            body["usage"]["total_tokens"] += 1
            return GroqTransportResponse(200, json.dumps(body).encode())

        self.send.side_effect = invalid_usage
        failure = self.upload()
        self.assertEqual((failure.status_code, failure.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        self.assertEqual(self.slots, ["F1"])
        self.assertEqual(AiDispatch.objects.get().status, "OUTCOME_UNKNOWN")

    def test_unreconciled_content_failure_never_advances_to_next_frame(self):
        self.vision["F1"]["observations"] = deepcopy(self.vision["F3"]["observations"])
        with patch("apps.ai.governance._settle_success", side_effect=DatabaseError("synthetic reconciliation failure")):
            failure = self.upload()
        self.assertEqual((failure.status_code, failure.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        self.assertEqual(self.slots, ["F1"])
        self.assertEqual(AiDispatch.objects.get().status, "OUTCOME_UNKNOWN")

    def test_full_result_without_direct_observation_cannot_synthesize(self):
        for reply in self.vision.values():
            reply["observations"] = [{
                "category": "PRODUCTION", "certainty": "INFERRED", "description": "Có thể thêm viền vàng.",
            }]
        result = self.upload()
        self.assertEqual(result.data["status"], "NO_EVIDENCE")
        self.assertEqual(self.synth(result.data, approved_suggestions=[0]).status_code, 400)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertFalse(AiProposal.objects.exists())

    def test_partial_is_tenant_scoped_and_hides_expired_result(self):
        analysis = self.upload_partial()
        for workspace in (self.foreign_workspace, self.other_workspace):
            detail = self.video_url("detail", analysis_id=analysis["id"], workspace=workspace)
            self.assertEqual(self.client.get(detail).status_code, 404)
        self.elapsed += timedelta(hours=24)
        expired = self.client.get(self.video_url("detail", analysis_id=analysis["id"])).data
        self.assertEqual((expired["status"], expired["frames"], expired["observations"]), ("EXPIRED", [], []))
        self.assertNotIn("partial", expired)
        self.assertEqual(self.synth(analysis, accept_partial=True).status_code, 410)
        self.assertEqual(self.slots, list(TIMESTAMPS))

    def test_unexpected_settlement_failure_does_not_publish_partial_result(self):
        settle = governance._settle_success

        def fail_after_f2(**kwargs):
            if self.slots == ["F1", "F2"] and kwargs.get("persist"):
                raise DatabaseError("synthetic settlement failure")
            return settle(**kwargs)

        key = uuid4()
        with patch("apps.ai.governance._settle_success", side_effect=fail_after_f2):
            response = self.upload(key=key)
        self.assertEqual((response.status_code, response.data["code"]), (503, "PROVIDER_UNAVAILABLE"))
        replay = self.upload(key=key)
        self.assertEqual((replay.status_code, replay.data["status"]), (200, "FAILED"))
        self.assertIsNone(AiVideoAnalysis.objects.get().result)
        self.assertFalse(AiProposal.objects.exists())
        self.assertEqual(self.slots, ["F1", "F2"])

    def test_final_success_publication_failure_rolls_back_successful_settlement(self):
        self.vision["F3"]["observations"] = [FINDING_F3]
        save = AiVideoAnalysis.save

        def fail_final_publish(row, *args, **kwargs):
            if row.status == AiVideoAnalysis.Status.SUCCEEDED:
                raise DatabaseError("synthetic publication failure")
            return save(row, *args, **kwargs)

        with patch.object(AiVideoAnalysis, "save", fail_final_publish):
            failed = self.upload()
        self.assertEqual((failed.status_code, failed.data["code"]), (503, "PROVIDER_UNAVAILABLE"))
        self.assertIsNone(AiVideoAnalysis.objects.get(status=AiVideoAnalysis.Status.FAILED).result)
        self.assertEqual(self.slots, list(TIMESTAMPS))
        self.assertEqual(list(AiDispatch.objects.order_by("dispatched_at").values_list("status", flat=True)),
                         ["SUCCEEDED", "SUCCEEDED", "RECONCILED"])

    def test_full_three_frame_result_remains_compatible_without_consent(self):
        self.vision["F3"]["observations"] = [FINDING_F3]
        response = self.upload()
        self.assertEqual((response.status_code, response.data["status"]), (201, "SUCCEEDED"))
        self.assertNotIn("partial", response.data)
        self.assertEqual(len(response.data["frames"]), 3)
        key = uuid4()
        draft = self.synth(response.data, key=key)
        self.assertEqual(draft.status_code, 201, draft.data)
        self.assertEqual(self.synth(response.data, key=key, accept_partial=False).data, draft.data)
        self.assertEqual(self.synthesis_wire["frames"], {"F1": 0, "F3": 4800})
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertEqual(AiProposal.objects.count(), 1)
        self.assertFalse(Task.objects.exists())
