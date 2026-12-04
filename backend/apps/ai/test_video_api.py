"""Video lifecycle through Django and PostgreSQL, without provider egress."""

import json
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import timedelta
from decimal import Decimal
from functools import partial
from io import StringIO
from threading import Event
from unittest.mock import patch
from uuid import uuid4

from django.core.management import call_command
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import close_old_connections
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient, APITestCase, APITransactionTestCase

from apps.tasks.models import Task, TaskAssignment

from .groq_adapter import GROQ_MODEL, GroqTransportResponse
from .models import AiBudgetBucket, AiDispatch, AiProposal, AiVideoAnalysis
from .test_groq_integration import SETTINGS, GroqData
from .video_media import PreparedVideo, VideoFrame
from .video_vision import VISION_MODEL


@contextmanager
def fake_media(upload, *, max_frames):
    assert upload.read() == b"synthetic video"
    assert 1 <= max_frames <= 3
    yield PreparedVideo({"duration_ms": 4000, "width": 160, "height": 90, "container": "mp4"},
                        (VideoFrame("F1", 1250, b"\xff\xd8\xff\xd9"),))


def fake_groq(*, vision_usage=(2248, 80), **kwargs):
    wire = json.loads(kwargs["body"])
    name = wire["response_format"]["json_schema"]["name"]
    assert wire["response_format"]["json_schema"]["strict"] is True
    if name == "hustlytasker_video_frame_v1":
        assert wire["model"] == VISION_MODEL
        text, image = wire["messages"][1]["content"]
        assert image["type"] == "image_url" and image["image_url"]["url"].startswith("data:image/jpeg;base64,")
        payload = {**json.loads(text["text"]), "observations": [{"category": "GRAPHICS", "certainty": "OBSERVED",
                   "description": "Logo ở góc phải."}]}
        prompt_tokens, output_tokens = vision_usage
    else:
        assert name == "hustlytasker_video_task_plan_v2" and wire["model"] == GROQ_MODEL
        data = json.loads(wire["messages"][1]["content"])
        assert data["frames"] == {"F1": 1250}
        assert data["observations"][0][2] == "F1"
        assert data["requirements"] == "Thêm phụ đề." and data["count"] == 1
        payload = {"tasks": [{"title": "Dựng theo video mẫu", "description": "Đặt logo tại F1 và thêm phụ đề.",
                              "priority": "MEDIUM", "estimated_hours": 2.5, "completion_refs": ["O1"]}],
                   "assumptions": [], "warnings": []}
        prompt_tokens, output_tokens = 300, 80
    return GroqTransportResponse(200, json.dumps({
        "object": "chat.completion", "model": wire["model"],
        "choices": [{"index": 0, "finish_reason": "stop", "message": {
            "role": "assistant", "content": json.dumps(payload),
        }}],
        "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": output_tokens,
                  "total_tokens": prompt_tokens + output_tokens},
    }).encode())


class VideoData(GroqData):
    def prepare_video_case(self):
        self.prepare_groq()
        self.send.side_effect = fake_groq
        self.ready = self.enterContext(patch("apps.ai.video_media.media_ready", return_value=True))
        self.decode = self.enterContext(patch("apps.ai.video_media.prepare_video", side_effect=fake_media))

    def video_url(self, name="list", *, analysis_id=None, workspace=None):
        workspace = workspace or self.workspace
        scope = {"profile_id": workspace.profile_id, "workspace_id": workspace.pk}
        if analysis_id:
            scope["analysis_id"] = analysis_id
        return reverse(f"ai:video-analysis-{name}", kwargs=scope)

    def upload(self, *, key=None, consent="true", content=b"synthetic video", client=None):
        return (client or self.client).post(self.video_url(),
             {"video": SimpleUploadedFile("video.mp4", content, content_type="video/mp4"), "share_consent": consent},
             format="multipart", HTTP_IDEMPOTENCY_KEY=str(key or uuid4()))

    def synth(self, result, *, key=None, **edited):
        payload = {"task_count": 1, "requirements": "Thêm phụ đề.",
                   "observations": result.get("observations", []), **edited}
        return self.client.post(self.video_url("propose", analysis_id=result["id"]), payload,
                                format="json", HTTP_IDEMPOTENCY_KEY=str(key or uuid4()))


@override_settings(**SETTINGS, AI_VIDEO_ENABLED=True, AI_GROQ_TOKENS_PER_MINUTE=8000)
class VideoAPITests(VideoData, APITestCase):
    def setUp(self):
        self.prepare_video_case()

    @override_settings(AI_VIDEO_MAX_FRAMES=3, AI_GROQ_TOKENS_PER_MINUTE=6000, AI_VISION_TOKENS_PER_MINUTE=6000)
    def test_low_usage_video_to_approved_task_and_recovery_do_not_repeat_sends(self):
        self.send.side_effect = partial(fake_groq, vision_usage=(908, 355))
        available = self.client.options(self.video_url())
        self.assertTrue(available.data["video_analysis"]["enabled"])
        self.assertEqual(available.data["video_analysis"]["max_frames"], 3)
        self.assertEqual(available.data["video_analysis"]["max_frames_per_upload"], 1)
        self.assertFalse(AiBudgetBucket.objects.exists())
        self.assertFalse(AiDispatch.objects.exists())
        key = uuid4()
        with self.assertLogs("apps.ai.video_vision", level="WARNING"):
            upload = self.upload(key=key)
        self.assertEqual(upload.status_code, 201, upload.data)
        result = upload.data
        self.assertEqual(result["status"], "SUCCEEDED")
        self.assertEqual(result["frames"], [{"id": "F1", "timestamp_ms": 1250}])
        self.assertNotIn("base64", str(AiVideoAnalysis.objects.get().result))
        self.assertEqual(self.upload(key=key).data, result)
        self.assertEqual(self.upload(key=key, content=b"changed").status_code, 409)
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"])).data, result)
        self.assertFalse(Task.objects.exists())
        self.assertFalse(AiProposal.objects.exists())
        vision = AiDispatch.objects.get(feature="video_analysis")
        self.assertEqual((vision.input_tokens, vision.output_tokens), (908, 355))
        self.assertEqual((vision.input_token_limit, vision.output_token_limit), (4096, 512))
        self.assertIsNone(vision.billed_cost)
        cache.clear()

        finding = result["observations"][0]
        self.assertEqual(self.synth(result, observations=[{**finding, "frame_ids": ["F9"]}]).status_code, 400)
        self.assertEqual(self.synth(result, observations=[
            {**finding, "description": "Logo cần thay bằng mẫu của nhóm."},
        ]).status_code, 400)
        synth_key = uuid4()
        deadline = "2027-02-01T10:30:00+07:00"
        blocked = self.synth(result, key=synth_key, observations=[finding], target_deadline=deadline)
        self.assertEqual((blocked.status_code, blocked.data["code"]), (429, "RATE_LIMITED"))
        self.send.assert_called_once()
        cache.clear()
        self.enterContext(patch("apps.ai.governance.timezone.now",
                                return_value=vision.dispatched_at + timedelta(seconds=61)))
        generated = self.synth(result, key=synth_key, observations=[finding], target_deadline=deadline)
        self.assertEqual(generated.status_code, 201, generated.data)
        proposal = generated.data
        self.assertEqual(self.synth(result, key=synth_key, observations=[finding], target_deadline="2027-02-01T03:30:00Z").data, proposal)
        cache.clear()
        self.assertEqual(self.synth(result, key=uuid4()).status_code, 409)
        self.assertFalse(Task.objects.exists())
        self.assertEqual(self.send.call_count, 2)
        self.assertEqual(self.decode.call_count, 1)
        self.assertEqual(self.decode.call_args.kwargs["max_frames"], 1)
        self.assertFalse(self.openai_send.called)
        self.assertEqual(set(AiDispatch.objects.values_list("feature", "model")),
                         {("video_analysis", VISION_MODEL), ("task_plan", GROQ_MODEL)})
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"])).data["proposal_id"],
                         str(proposal["proposal_id"]))
        payload = proposal["payload"]
        payload["tasks"][0]["estimated_hours"] = "3.25"
        self.assertEqual(self.confirm(proposal, payload=payload).status_code, 201)
        task = Task.objects.get()
        self.assertEqual(task.estimated_hours, Decimal("3.25"))
        self.assertEqual(self.client.get(self.task_url(task.pk)).data["estimated_hours"], "3.25")
        self.assertFalse(TaskAssignment.objects.exists())
        self.assertEqual(self.send.call_count, 2)

    @override_settings(AI_GROQ_TOKENS_PER_MINUTE=4096)
    def test_readiness_blocks_configuration_that_cannot_reserve_a_single_frame(self):
        response = self.client.options(self.video_url())
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["video_analysis"]["max_frames_per_upload"], 0)
        self.assertEqual(response.data["video_analysis"]["reason"], "AI_NOT_CONFIGURED")
        self.assertFalse(response.data["video_analysis"]["enabled"])
        self.assertFalse(AiBudgetBucket.objects.exists())
        self.assertFalse(AiDispatch.objects.exists())
        self.assertFalse(self.decode.called)
        self.assertFalse(self.send.called)

    def test_expiry_hides_result_before_manual_cleanup_and_keeps_ledger(self):
        uploaded = self.upload()
        self.assertEqual(uploaded.status_code, 201, uploaded.data)
        row = AiVideoAnalysis.objects.get()
        now = timezone.now()
        AiVideoAnalysis.objects.filter(pk=row.pk).update(created_at=now - timedelta(hours=25), expires_at=now)
        result = self.client.get(self.video_url("detail", analysis_id=row.pk)).data
        self.assertEqual((result["status"], result["metadata"], result["observations"]), ("EXPIRED", None, []))
        self.assertEqual(self.synth(result).status_code, 410)
        row.refresh_from_db()
        self.assertIsNotNone(row.result)
        call_command("clear_expired_video_analyses", stdout=StringIO())
        row.refresh_from_db()
        self.assertIsNotNone(row.result)
        call_command("clear_expired_video_analyses", "--apply", stdout=StringIO())
        call_command("clear_expired_video_analyses", "--apply", stdout=StringIO())
        row.refresh_from_db()
        self.assertIsNone(row.result)
        self.assertGreaterEqual(row.scrubbed_at, row.expires_at)
        self.assertEqual(AiDispatch.objects.count(), 1)

    def test_permission_consent_csrf_scope_and_unavailable_decoder(self):
        anonymous = APIClient()
        self.assertIn(self.upload(client=anonymous).status_code, (401, 403))
        csrf = APIClient(enforce_csrf_checks=True)
        csrf.force_login(self.owner)
        self.assertEqual(self.upload(client=csrf).status_code, 403)
        self.assertEqual(self.upload(consent="false").status_code, 400)
        self.ready.return_value = False
        self.assertEqual(self.upload().status_code, 503)
        self.assertFalse(AiVideoAnalysis.objects.exists())
        self.assertFalse(self.decode.called)
        self.assertFalse(self.send.called)
        self.ready.return_value = True
        result = self.upload().data
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"],
                                                       workspace=self.foreign_workspace)).status_code, 404)
        self.assertEqual(self.client.get(self.video_url("detail", analysis_id=result["id"],
                                                       workspace=self.other_workspace)).status_code, 404)

    def test_provider_failure_keeps_terminal_sanitized_receipt_and_never_resends(self):
        self.send.side_effect = TimeoutError("private diagnostic")
        key = uuid4()
        failure = self.upload(key=key)
        self.assertEqual((failure.status_code, failure.data["code"]), (504, "PROVIDER_TIMEOUT"))
        self.assertNotIn("private diagnostic", str(failure.data))
        recovered = self.upload(key=key)
        self.assertEqual((recovered.status_code, recovered.data["status"], recovered.data["observations"]), (200, "FAILED", []))
        self.assertEqual(self.send.call_count, 1)
        self.assertFalse(AiProposal.objects.exists())

    def test_reject_video_draft_uses_existing_terminal_flow(self):
        upload = self.upload()
        self.assertEqual(upload.status_code, 201, upload.data)
        draft = self.synth(upload.data)
        self.assertEqual(draft.status_code, 201, draft.data)
        rejected = self.client.post(self.url("proposal-reject", proposal=draft.data),
                                    {"proposal_revision": draft.data["revision"]}, format="json")
        self.assertEqual(rejected.status_code, 200, rejected.data)
        self.assertEqual(rejected.data["status"], "REJECTED")
        self.assertFalse(Task.objects.exists())
        self.assertEqual(self.send.call_count, 2)


@override_settings(**SETTINGS, AI_VIDEO_ENABLED=True, AI_GROQ_TOKENS_PER_MINUTE=8000)
class VideoConcurrencyTests(VideoData, APITransactionTestCase):
    def setUp(self):
        self.prepare_video_case()

    def test_same_key_during_processing_cannot_dispatch_a_second_time(self):
        started, release = Event(), Event()
        key = uuid4()

        def send(**kwargs):
            started.set()
            if not release.wait(timeout=10):
                raise AssertionError("Concurrent replay was not released.")
            return fake_groq(**kwargs)

        def first():
            close_old_connections()
            try:
                browser = APIClient()
                browser.force_authenticate(self.owner)
                return self.upload(key=key, client=browser)
            finally:
                close_old_connections()

        self.send.side_effect = send
        with ThreadPoolExecutor(max_workers=1) as pool:
            original = pool.submit(first)
            try:
                self.assertTrue(started.wait(timeout=10))
                replay = self.upload(key=key)
                self.assertEqual((replay.status_code, replay.data["status"]), (200, "PROCESSING"))
            finally:
                release.set()
            self.assertEqual(original.result(timeout=10).status_code, 201)
        self.assertEqual(self.send.call_count, 1)
        self.assertEqual(AiVideoAnalysis.objects.count(), 1)
