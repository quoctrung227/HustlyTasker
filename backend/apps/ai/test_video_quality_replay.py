"""Offline quality regressions from the controlled synthetic Groq retest."""

import json
from contextlib import contextmanager
from copy import deepcopy
from datetime import timedelta
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from django.core.cache import cache
from django.test import override_settings
from rest_framework.test import APITestCase

from apps.tasks.models import Task, TaskAssignment

from .groq_adapter import GROQ_MODEL, GroqTransportResponse
from .models import AiDispatch, AiProposal, AiVideoAnalysis
from .test_groq_integration import SETTINGS
from .test_video_api import VideoData
from .video_media import PreparedVideo, VideoFrame
from .video_vision import VISION_MODEL


RETEST = json.loads((Path(__file__).parent / "testdata/groq_video_single_frame_retest.json").read_text(encoding="utf-8"))
TECHNIQUE = "Có thể thêm gạch nhấn vàng."
VERIFIED_DRAFT = {
    "tasks": [{
        "title": "Dựng intro theo khung F1",
        "description": "Dựng intro 6 giây. Giữ hình vuông vàng bên phải và thêm phụ đề.",
        "priority": "HIGH",
        "estimated_hours": None,
        "completion_refs": ["O1", "MEDIA"],
    }],
    "assumptions": [],
    "warnings": [],
}


@contextmanager
def pinned_frame(upload, *, max_frames):
    assert upload.read() == b"synthetic video" and max_frames == 1
    yield PreparedVideo(
        {"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
        (VideoFrame("F1", 0, b"\xff\xd8\xff\xd9"),),
    )


@override_settings(**SETTINGS, AI_VIDEO_ENABLED=True, AI_GROQ_TOKENS_PER_MINUTE=6000, AI_VISION_TOKENS_PER_MINUTE=6000)
class VideoQualityReplayTests(VideoData, APITestCase):
    def setUp(self):
        self.prepare_video_case()
        self.decode.side_effect = pinned_frame
        self.vision = deepcopy(RETEST["vision"])
        self.draft = deepcopy(RETEST["synthesis"])
        self.synthesis_wire = None
        self.send.side_effect = self.reported_completion

    def reported_completion(self, *, body, **_):
        doc = json.loads(body)
        self.assertIs(doc["response_format"]["json_schema"]["strict"], True)
        if doc["model"] == VISION_MODEL:
            _, image = doc["messages"][1]["content"]
            self.assertEqual(image["image_url"]["url"], "data:image/jpeg;base64,/9j/2Q==")
            output, inputs, outputs = self.vision, 908, 303
        else:
            self.assertEqual(doc["model"], GROQ_MODEL)
            self.assertEqual(doc["response_format"]["json_schema"]["name"], "hustlytasker_video_task_plan_v2")
            self.synthesis_prompt = doc["messages"][0]["content"]
            self.synthesis_wire = json.loads(doc["messages"][1]["content"])
            output, inputs, outputs = self.draft, 726, 512
        return GroqTransportResponse(200, json.dumps({
            "object": "chat.completion",
            "model": doc["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": json.dumps(output, ensure_ascii=False),
            }}],
            "usage": {"prompt_tokens": inputs, "completion_tokens": outputs, "total_tokens": inputs + outputs},
        }).encode())

    def analysis(self):
        with self.assertLogs("apps.ai.video_vision", level="WARNING"):
            response = self.upload()
        self.assertEqual(response.status_code, 201, response.data)
        return response.data

    def after_quota_window(self):
        first = AiDispatch.objects.get(feature="video_analysis")
        return patch("apps.ai.governance.timezone.now", return_value=first.dispatched_at + timedelta(seconds=61))

    def test_historical_motion_and_font_claims_are_downgraded_and_original_draft_rejected(self):
        for task in self.draft["tasks"]:
            task["completion_refs"] = ["O1"]
        analysis = self.analysis()
        findings = analysis["observations"]
        for phrase in ("chuyển động dọc", "monospace", "trượt lên"):
            finding = next(item for item in findings if phrase in item["description"])
            self.assertNotEqual(finding["certainty"], "OBSERVED")
            self.assertEqual(finding["frame_ids"], ["F1"])
        self.assertTrue(any(item["certainty"] == "OBSERVED" and "MỞ ĐẦU" in item["description"] for item in findings))

        with self.after_quota_window():
            key = uuid4()
            response = self.synth(analysis, key=key)
            self.assertEqual((response.status_code, response.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
            self.assertEqual(self.synth(analysis, key=key).status_code, 409)
        supplied = json.dumps(self.synthesis_wire["observations"], ensure_ascii=False)
        for phrase in ("chuyển động dọc", "monospace", "trượt lên"):
            self.assertNotIn(phrase, supplied)
        self.assertFalse(AiProposal.objects.exists())
        self.assertFalse(Task.objects.exists())
        self.assertEqual(self.send.call_count, 2)
        self.assertFalse(self.openai_send.called)

    def test_unsupported_fps_is_rejected_without_any_motion_claim(self):
        self.draft = deepcopy(VERIFIED_DRAFT)
        self.draft["tasks"][0]["description"] += " Xuất ở 30 fps."
        analysis = self.analysis()
        with self.after_quota_window():
            response = self.synth(analysis, requirements="Thêm phụ đề. Không dùng 30 fps.")
        self.assertEqual((response.status_code, response.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
        self.assertFalse(AiProposal.objects.exists())
        self.assertEqual(self.send.call_count, 2)

    def test_unrequested_default_bitrate_is_rejected_without_retry(self):
        self.draft = deepcopy(VERIFIED_DRAFT)
        self.draft["tasks"][0]["description"] += " Xuất bản với bitrate mặc định."
        analysis = self.analysis()
        key = uuid4()
        with self.after_quota_window():
            response = self.synth(analysis, key=key, requirements="Thêm phụ đề.")
            self.assertEqual((response.status_code, response.data["code"]), (502, "INVALID_PROVIDER_RESPONSE"))
            self.assertEqual(self.synth(analysis, key=key, requirements="Thêm phụ đề.").status_code, 409)
        self.assertEqual(self.send.call_count, 2)
        self.assertFalse(AiProposal.objects.exists())
        self.assertFalse(Task.objects.exists())

    def test_approval_keeps_provenance_and_nullable_hours_until_single_confirm(self):
        self.vision["observations"].append({
            "category": "PRODUCTION", "certainty": "INFERRED", "description": TECHNIQUE,
        })
        self.draft = deepcopy(VERIFIED_DRAFT)
        self.draft["tasks"][0]["completion_refs"] = ["O1", "P1", "MANAGER", "MEDIA"]
        self.draft["tasks"][0]["description"] += " Xuất ở 24 fps và bitrate 4 Mbps."
        brief = "Add subtitles. Export at 24 fps and 4 Mbps. Write the title and description in Vietnamese."
        analysis = self.analysis()
        findings = analysis["observations"]
        approved = next(index for index, row in enumerate(findings) if row["description"] == TECHNIQUE)
        observed = next(row for row in findings if row["category"] == "GRAPHICS")
        unverified = next(index for index, row in enumerate(findings) if "chuyển động dọc" in row["description"])

        invalid = self.synth(analysis, approved_suggestions=[approved + len(findings)])
        self.assertEqual(invalid.status_code, 400)
        self.assertEqual(self.synth(analysis, approved_suggestions=[unverified]).status_code, 400)
        self.send.assert_called_once()
        cache.clear()

        with self.after_quota_window():
            proposal = self.synth(analysis, observations=[observed], approved_suggestions=[approved],
                                  requirements=brief)
            self.assertEqual(proposal.status_code, 201, proposal.data)
            self.assertEqual(len(self.synthesis_wire["observations"]), 1)
            self.assertEqual(self.synthesis_wire["observations"][0][2], "F1")
            self.assertIn(["F1", TECHNIQUE], self.synthesis_wire["approved"])
            self.assertEqual(self.synthesis_wire["requirements"], brief)
            self.assertIn("Title/desc: brief language unless requested", self.synthesis_prompt)
            self.assertIn("Brief sets needs; evidence guides.", self.synthesis_prompt)
            self.assertIn("No extra bitrate/codec/FPS/size/duration/FX/audio.", self.synthesis_prompt)
            self.assertIn("1-4 unique refs incl O", self.synthesis_prompt)
            self.assertFalse(Task.objects.exists())
            payload = proposal.data["payload"]
            self.assertIsNone(payload["tasks"][0]["estimated_hours"])
            description = payload["tasks"][0]["description"]
            self.assertEqual(payload["tasks"][0]["title"], VERIFIED_DRAFT["tasks"][0]["title"])
            self.assertIn("24 fps và bitrate 4 Mbps", description)
            self.assertIn("Tiêu chí hoàn thành", description)
            self.assertIn(f"Khớp với quan sát F1 «{observed['description']}»", description)
            self.assertIn(f"Thực hiện gợi ý đã duyệt F1 «{TECHNIQUE}»", description)
            self.assertNotIn("completion_refs", payload["tasks"][0])
            payload["tasks"][0]["estimated_hours"] = "3.25"
            key = uuid4()
            self.assertEqual(self.confirm(proposal.data, key=key, payload=payload).status_code, 201)
            self.assertEqual(self.confirm(proposal.data, key=key, payload=payload).status_code, 200)

        self.assertEqual(Task.objects.get().estimated_hours, Decimal("3.25"))
        self.assertEqual(Task.objects.get().description, description)
        self.assertFalse(TaskAssignment.objects.exists())
        self.assertEqual(self.send.call_count, 2)

    def test_legacy_result_is_reclassified_without_rewriting_server_evidence(self):
        analysis = self.analysis()
        row = AiVideoAnalysis.objects.get()
        result = deepcopy(row.result)
        claim = {"category": "OVERVIEW", "certainty": "OBSERVED", "description": "Nền đang chuyển động dọc.",
                 "frame_ids": ["F1"]}
        result["observations"].append(claim)
        AiVideoAnalysis.objects.filter(pk=row.pk).update(result=result)
        response = self.client.get(self.video_url("detail", analysis_id=analysis["id"]))
        self.assertEqual(response.status_code, 200)
        retrieved = next(item for item in response.data["observations"] if item["description"] == claim["description"])
        self.assertNotEqual(retrieved["certainty"], "OBSERVED")
        row.refresh_from_db()
        self.assertIn(claim, row.result["observations"])

    def test_new_synthesis_requires_explicitly_selected_observations(self):
        analysis = self.analysis()
        result = self.client.post(self.video_url("propose", analysis_id=analysis["id"]),
                                  {"task_count": 1, "requirements": "Thêm phụ đề."},
                                  format="json", HTTP_IDEMPOTENCY_KEY=str(uuid4()))
        self.assertEqual((result.status_code, set(result.data["fields"])), (400, {"observations"}))
        self.send.assert_called_once()
