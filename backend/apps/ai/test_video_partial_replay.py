"""Replay sanitized synthetic completions through Django with no provider egress."""

import json
from contextlib import contextmanager
from copy import deepcopy
from datetime import timedelta
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from django.core.cache import cache
from django.db import DatabaseError
from django.test import override_settings
from django.utils import timezone
from rest_framework.test import APITestCase

from apps.tasks.models import Task, TaskAssignment

from . import governance
from .groq_adapter import GROQ_MODEL, GroqTransportResponse
from .models import AiDispatch, AiProposal, AiVideoAnalysis
from .test_groq_integration import SETTINGS
from .test_video_api import VideoData
from .video_media import PreparedVideo, VideoFrame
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
        self.usage = dict(USAGE)
        self.decode.side_effect = pinned_frames
        self.send.side_effect = self.reported_completion
        self.elapsed = timedelta()
        self.pace_frames = True
        self.slots = []
        self.synthesis_wire = None
        self.draft_title = "Dựng intro theo khung F1"
        self.draft_description = "Giữ nét vàng dưới tiêu đề ở F1 và thêm phụ đề."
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
            content = {"tasks": [{
                "title": self.draft_title,
                "description": self.draft_description,
                "priority": "MEDIUM", "estimated_hours": None,
            }], "assumptions": [], "warnings": []}
        self.slots.append(slot)
        if self.pace_frames:
            self.elapsed += timedelta(seconds=61)
        inputs, outputs = self.usage[slot]
        return GroqTransportResponse(200, json.dumps({
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": json.dumps(content, ensure_ascii=False),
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

    def test_live_empty_first_frame_keeps_later_successes_and_confirms_once(self):
        self.replay_empty_first_frame()
        self.vision["F3"]["observations"] = [FINDING_F3]
        self.draft_title = "Dựng khung kết theo mẫu F3"
        self.draft_description = "Dựng khung kết theo hình vuông viền xanh ngọc tại F3 và thêm phụ đề."
        upload_key = uuid4()
        analysis = self.upload_partial(key=upload_key)
        self.assertEqual(analysis["frames"], [{"id": "F2", "timestamp_ms": 3000}, {"id": "F3", "timestamp_ms": 4800}])
        self.assertEqual(analysis["partial"], {"expected_frames": 3, "failed_frame": {
            "id": "F1", "timestamp_ms": 0, "error_code": "INVALID_PROVIDER_RESPONSE",
        }})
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
                         [("RECONCILED", "REPORTED"), *([("SUCCEEDED", "REPORTED")] * 3)])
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

    def test_multiple_failures_preserve_order_and_one_valid_frame(self):
        self.replay_empty_first_frame()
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
        analysis = self.upload_partial()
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
        self.replay_empty_first_frame()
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

    def test_failed_first_frame_usage_still_blocks_the_next_inside_same_minute(self):
        self.replay_empty_first_frame()
        self.pace_frames = False
        upload = self.upload()
        self.assertEqual((upload.status_code, upload.data["code"]), (429, "RATE_LIMITED"))
        self.assertEqual(self.slots, ["F1"])
        self.assertEqual(AiDispatch.objects.get().status, "RECONCILED")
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
        self.replay_empty_first_frame()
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
        self.assertEqual(result.data["status"], "SUCCEEDED")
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
        self.assertEqual(self.synthesis_wire["frames"], TIMESTAMPS)
        self.assertEqual(self.slots, [*TIMESTAMPS, "text"])
        self.assertEqual(AiProposal.objects.count(), 1)
        self.assertFalse(Task.objects.exists())
