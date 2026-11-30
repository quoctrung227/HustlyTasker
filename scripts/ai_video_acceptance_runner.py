"""Run the video acceptance flow through Django on a disposable fixture database."""

import argparse
from contextlib import nullcontext
from copy import deepcopy
from datetime import date, datetime, timedelta
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from secrets import token_urlsafe
import sys
import time
from unittest.mock import patch
from uuid import uuid4

from ai_video_acceptance_guard import (
    CLIP_SHA256,
    MIN_SPACING_SECONDS,
    TEXT_RESERVE,
    VISION_RESERVE,
    WINDOW_KIND,
    ControlledVideoGuard,
    redact_receipt,
)


REQUIREMENTS = (
    "Tạo đúng một việc dựng intro 6 giây. Giữ bố cục chữ bên trái, hình vuông vàng bên phải, "
    "nền xanh teal và chữ trắng sans-serif đậm. Dùng cắt thẳng để thử nghiệm, không đoán cảnh "
    "chưa xem. Xuất MP4 640×360."
)
DEADLINE = "2026-12-10T03:30:00Z"
DECODER_IMAGE = "sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21"
DEV_SYSTEM = "7671936116369391654"
RETEST_STAGE = Path(__file__).resolve().parents[1] / ".local_backups" / "HT-AI-MVP-VIDEO-RETEST"
REPLAYED_VISION_USAGE = (908, 355)
EXPECTED_MEDIA = {"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"}
EXPECTED_FRAMES = [{"id": "F1", "timestamp_ms": 0}]
OBSERVATIONS = [
    {"category": "TYPOGRAPHY", "certainty": "OBSERVED",
     "description": "Chữ trắng đậm không chân “MỞ ĐẦU” ở bên trái."},
    {"category": "GRAPHICS", "certainty": "OBSERVED",
     "description": "Hình vuông vàng ở bên phải và gạch ngang vàng dưới tiêu đề."},
    {"category": "PALETTE", "certainty": "OBSERVED",
     "description": "Nền xanh teal đậm, chữ trắng và điểm nhấn vàng."},
    {"category": "TRANSITIONS", "certainty": "UNKNOWN",
     "description": "Chưa xác định chuyển cảnh bằng khung hình tĩnh."},
]
DRAFT = {
    "tasks": [{"title": "Dựng intro đồ họa theo mẫu",
               "description": "Xuất MP4 640×360 dài 6 giây. Đặt chữ trắng sans-serif đậm bên trái trên nền teal, "
                              "hình vuông vàng bên phải theo F1. Thử chuyển cảnh bằng cắt thẳng.",
               "priority": "MEDIUM", "estimated_hours": 2.50}],
    "assumptions": [], "warnings": [],
}


class AcceptanceStop(Exception):
    """Only stable, non-sensitive codes belong in the run receipt."""


def require(condition, code):
    if not condition:
        raise AcceptanceStop(code)


def args_for_run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("fake", "live"), required=True)
    parser.add_argument("--fake-scenario", choices=("success", "timeout", "rate-limit", "malformed"), default="success")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--database", required=True)
    parser.add_argument("--system-id", required=True)
    parser.add_argument("--loopback-port", type=int, required=True)
    parser.add_argument("--clip", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--result", type=Path, required=True)
    parser.add_argument("--live-approval", type=Path)
    return parser.parse_args()


def verify_receipts(args):
    scenario = "live" if args.mode == "live" else f"fake-{args.fake_scenario}"
    run = RETEST_STAGE / f"{scenario}-{args.run_id}"
    require(run.is_dir() and run.resolve() == run
            and args.ledger.resolve() == run / "dispatch.sqlite"
            and args.result.resolve() == run / "result.json"
            and not args.ledger.exists() and not args.result.exists(),
            "RETEST_RECEIPT_PATH")
    if args.mode == "fake":
        require(args.live_approval is None, "REHEARSAL_RECEIVED_LIVE_APPROVAL")
        return

    proof = args.live_approval
    marker = RETEST_STAGE / "video-retest-once.json"
    require(proof is not None and proof.resolve() == run / "live-approval.json"
            and proof.is_file() and 0 < proof.stat().st_size <= 4096
            and marker.resolve() == marker and marker.is_file() and 0 < marker.stat().st_size <= 4096,
            "LIVE_RETEST_APPROVAL_MISSING")
    latch = json.loads(marker.read_text(encoding="utf-8-sig"))
    require(latch.get("window_kind") == WINDOW_KIND and latch.get("run_id") == args.run_id,
            "LIVE_RETEST_LATCH_DOES_NOT_MATCH")
    approval = json.loads(proof.read_text(encoding="utf-8-sig"))
    required = ("owner_retest_approved", "free_tier_confirmed", "model_access_confirmed",
                "quota_confirmed", "rehearsal_verified")
    require(approval == {
                "window_kind": WINDOW_KIND, "run_id": args.run_id, "system_id": args.system_id,
                "max_vision_requests": 1, "max_synthesis_requests": 1, "min_spacing_seconds": MIN_SPACING_SECONDS,
                "api_budget_usd": "0", **dict.fromkeys(required, True),
            } and all(approval[k] is True for k in required)
            and all(type(approval[k]) is int for k in ("max_vision_requests", "max_synthesis_requests", "min_spacing_seconds")),
            "LIVE_RETEST_APPROVAL_DOES_NOT_MATCH")


def verify_environment(args):
    require(re.fullmatch(r"[0-9a-f]{32}", args.run_id) is not None
            and args.database == f"ht_video_acceptance_{args.run_id}"
            and re.fullmatch(r"[1-9][0-9]{17,20}", args.system_id) is not None
            and args.system_id != DEV_SYSTEM
            and 1024 <= args.loopback_port <= 65535 and args.loopback_port != 5432,
            "ISOLATED_TARGET_ARGUMENTS")
    require(os.environ.get("DJANGO_SETTINGS_MODULE") == "config.settings"
            and os.environ.get("DJANGO_ENVIRONMENT") == "development"
            and os.environ.get("POSTGRES_DB") == args.database
            and os.environ.get("POSTGRES_HOST") == "127.0.0.1"
            and os.environ.get("POSTGRES_PORT") == str(args.loopback_port)
            and not os.environ.get("PGSERVICE")
            and not os.environ.get("OPENAI_API_KEY"),
            "ISOLATED_PROCESS_ENVIRONMENT")
    key_present = bool(os.environ.get("GROQ_API_KEY"))
    require(key_present == (args.mode == "live") and (args.mode == "fake" or args.fake_scenario == "success"),
            "PROVIDER_PROCESS_ENVIRONMENT")
    require(args.clip.is_file() and args.clip.stat().st_size == 16477
            and sha256(args.clip.read_bytes()).hexdigest() == CLIP_SHA256,
            "SYNTHETIC_CLIP_IDENTITY")
    verify_receipts(args)


def verify_django(args):
    from django.conf import settings
    from django.db import connection
    from django.db.migrations.executor import MigrationExecutor

    from apps.ai.live_runtime import availability_reason
    from apps.ai.video_media import media_ready

    require(not settings.DEBUG and "testserver" in settings.ALLOWED_HOSTS
            and settings.MAILERS["default"]["BACKEND"] == "django.core.mail.backends.locmem.EmailBackend"
            and settings.AI_PROVIDER == "groq" and settings.AI_MODEL == "openai/gpt-oss-120b"
            and settings.AI_LIVE_ENABLED is True and settings.AI_VIDEO_ENABLED is True
            and settings.AI_GROQ_FREE_TIER_CONFIRMED is True and settings.AI_CONTROLLED_LIVE is False
            and settings.AI_FIXTURE_ENABLED is False and settings.TRASH_PURGE_ENABLED is False
            and settings.AI_VIDEO_DECODER_IMAGE == DECODER_IMAGE
            and settings.AI_VISION_MODEL == "qwen/qwen3.8-27b",
            "DJANGO_RUNTIME_CONFIGURATION")
    require(settings.AI_GROQ_MAX_INPUT_TOKENS == settings.AI_VISION_MAX_INPUT_TOKENS == 4096
            and settings.AI_GROQ_MAX_OUTPUT_TOKENS == 1024 and settings.AI_VISION_MAX_OUTPUT_TOKENS == 512
            and settings.AI_GROQ_TOKENS_PER_MINUTE == settings.AI_VISION_TOKENS_PER_MINUTE == 6000
            and settings.AI_VIDEO_MAX_FRAMES == 1,
            "QUOTA_CONFIGURATION")
    require(connection.vendor == "postgresql" and connection.settings_dict["HOST"] == "127.0.0.1"
            and connection.settings_dict["NAME"] == args.database
            and connection.settings_dict["PORT"] == args.loopback_port,
            "DJANGO_DATABASE_CONFIGURATION")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT current_database(), system_identifier::text, "
            "current_setting('transaction_read_only'), current_setting('server_version_num') "
            "FROM pg_control_system()"
        )
        name, system_id, read_only, version = cursor.fetchone()
        require((name, system_id, read_only, version) == (args.database, args.system_id, "off", "160014"),
                "DATABASE_IDENTITY")
    executor = MigrationExecutor(connection)
    applied = executor.loader.applied_migrations
    require(len(applied) == 48 and ("ai", "0005_video_analysis") in applied
            and not executor.migration_plan(executor.loader.graph.leaf_nodes()),
            "ISOLATED_MIGRATION_HISTORY")
    if args.mode == "live":
        require(availability_reason() is None, "LIVE_PROVIDER_CONFIGURATION")
    require(media_ready(), "DECODER_NOT_READY")
    return {"database": name, "system_id": system_id, "migration_count": len(applied),
            "server_version_num": version, "plan_empty": True}


def fake_post(scenario):
    from apps.ai.groq_adapter import GroqTransportResponse

    def send(transport, *, body, **_):
        wire = json.loads(body)
        frame = wire["response_format"]["json_schema"]["name"] == "hustlytasker_video_frame_v1"
        if frame and scenario == "timeout":
            raise TimeoutError()
        if frame and scenario == "rate-limit":
            return GroqTransportResponse(429, b"", "61")
        if frame:
            metadata = json.loads(wire["messages"][1]["content"][0]["text"])
            answer = {**metadata, "observations": OBSERVATIONS}
        else:
            answer = DRAFT
        completion = "Invalid JSON" if frame and scenario == "malformed" else json.dumps(answer, ensure_ascii=False)
        input_tokens, output_tokens = REPLAYED_VISION_USAGE if frame else (620, 141)
        payload = {
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": completion}}],
            "usage": {"prompt_tokens": input_tokens, "completion_tokens": output_tokens,
                      "total_tokens": input_tokens + output_tokens},
        }
        return GroqTransportResponse(200, json.dumps(payload, ensure_ascii=False).encode())

    return send


def seed_fixture():
    from django.contrib.auth import get_user_model
    from django.contrib.sessions.models import Session

    from apps.ai.models import AiDispatch, AiProposal, AiVideoAnalysis
    from apps.tasks.models import Task, TaskAssignment
    from apps.workspace.models import Profile, Workspace
    from apps.workspace.services import create_profile_with_owner

    user_model = get_user_model()
    require(not any(model.objects.exists() for model in (
        user_model, Profile, Workspace, Task, TaskAssignment, Session, AiDispatch, AiProposal, AiVideoAnalysis,
    )), "DATABASE_FIXTURE_NOT_EMPTY")
    password = token_urlsafe(32)
    actor = user_model.objects.create_user(username="video-acceptance", email="video-acceptance@example.test",
                                           password=password)
    profile = create_profile_with_owner(name="Video Acceptance Synthetic", owner=actor)
    workspace = Workspace.objects.create(profile=profile, owner=actor, name="Video Acceptance Fixture",
                                         period=date(2026, 11, 1))
    return actor.email, password, {"profile_id": profile.pk, "workspace_id": workspace.pk}


def expect(response, code, failure):
    require(response.status_code == code, f"{failure}_HTTP_{response.status_code}")
    return response.data


def capture_status(evidence, name, response):
    evidence[f"{name}_http_status"] = response.status_code
    if response.status_code >= 400 and isinstance(response.data, dict):
        code = response.data.get("code")
        if isinstance(code, str) and re.fullmatch(r"[A-Z_]{1,64}", code):
            evidence[f"{name}_error_code"] = code


def client_for_actor(email, password):
    from django.urls import reverse
    from rest_framework.test import APIClient

    client = APIClient(enforce_csrf_checks=True)
    csrf = reverse("accounts:csrf")
    token = expect(client.get(csrf), 200, "CSRF_BOOTSTRAP")["csrf_token"]
    expect(client.post(reverse("accounts:login"), {"email": email, "password": password}, format="json",
                       HTTP_X_CSRFTOKEN=token), 200, "LOGIN")
    client.credentials(HTTP_X_CSRFTOKEN=expect(client.get(csrf), 200, "SESSION_CSRF")["csrf_token"])
    return client


def vision_grounding(analysis):
    """Record basic fixture anchors and preserve full findings for human review."""
    rows = analysis["observations"]
    observed = " ".join(row["description"].casefold() for row in rows if row["certainty"] == "OBSERVED")
    categories = {row["category"] for row in rows}
    return {
        "opening_title": "mở đầu" in observed,
        "yellow_square": any("hình vuông" in row["description"].casefold() and "vàng" in row["description"].casefold()
                             for row in rows if row["certainty"] == "OBSERVED"),
        "text_left": "trái" in observed,
        "graphic_right": "phải" in observed,
        "light_text": any(term in observed for term in ("trắng", "sáng")),
        "palette_category": "PALETTE" in categories,
        "graphics_category": "GRAPHICS" in categories,
        "typography_category": "TYPOGRAPHY" in categories,
        "unsampled_scenes": ["F2 (3000 ms)", "F3 (4800 ms)"],
    }


def draft_grounding(draft):
    description = draft["description"].casefold()
    return {
        "graphics": "vuông" in description,
        "typography": any(term in description for term in ("sans", "không chân", "chữ đậm")),
        "palette": "vàng" in description and ("teal" in description or "xanh" in description),
        "editing": any(term in description for term in ("cắt thẳng", "chuyển cảnh", "hiệu ứng")),
    }


def exercise(args, guard, evidence):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.urls import reverse
    from django.utils import timezone
    from rest_framework.test import APIClient

    from apps.ai.governance import _groq_capacity
    from apps.ai.live_runtime import live_runtime
    from apps.ai.models import AiDispatch, AiProposal
    from apps.tasks.models import Task, TaskAssignment

    email, password, scope = seed_fixture()
    actor = client_for_actor(email, password)
    path = reverse("ai:video-analysis-list", kwargs=scope)
    available = expect(actor.options(path), 200, "VIDEO_OPTIONS")
    require(available["video_analysis"]["enabled"] is True, "VIDEO_UNAVAILABLE")
    upload_key = str(uuid4())
    clip = args.clip.read_bytes()
    require(sha256(clip).hexdigest() == CLIP_SHA256, "CLIP_CHANGED")

    def upload(client, key, consent="true"):
        return client.post(path, {"video": SimpleUploadedFile("synthetic-video.mp4", clip, content_type="video/mp4"),
                                  "share_consent": consent}, format="multipart", HTTP_IDEMPOTENCY_KEY=key)

    no_csrf = APIClient(enforce_csrf_checks=True)
    no_csrf.cookies = actor.cookies.copy()
    expect(upload(no_csrf, str(uuid4())), 403, "UPLOAD_WITHOUT_CSRF")
    expect(upload(actor, str(uuid4()), "false"), 400, "UPLOAD_WITHOUT_CONSENT")
    require(guard.snapshot()["attempt_count"] == 0 and not AiDispatch.objects.exists(), "PREVALIDATION_DISPATCHED")
    evidence["validation"] = {"csrf_denied": True, "consent_denied": True}
    first = upload(actor, upload_key)
    capture_status(evidence, "analysis", first)
    if args.fake_scenario != "success":
        run_failure(args, guard, evidence, first, upload, actor, upload_key)
        return
    analysis = expect(first, 201, "ANALYSIS")
    evidence["analysis"] = analysis
    require(analysis["status"] == "SUCCEEDED" and analysis["metadata"] == EXPECTED_MEDIA
            and analysis["frames"] == EXPECTED_FRAMES
            and all(row["frame_ids"] == ["F1"] for row in analysis["observations"]),
            "ANALYSIS_METADATA_OR_PROVENANCE")
    detail = {"analysis_id": analysis["id"], **scope}
    expect(actor.get(reverse("ai:video-analysis-detail", kwargs=detail)), 200, "ANALYSIS_DETAIL")
    require(expect(upload(actor, upload_key), 200, "ANALYSIS_REPLAY") == analysis
            and guard.snapshot()["attempt_count"] == 1 and not Task.objects.exists() and not AiProposal.objects.exists(),
            "ANALYSIS_REPLAY_OR_UNEXPECTED_TASK")
    verify_vision_settlement(guard, evidence)
    evidence["vision_grounding"] = vision_grounding(analysis)
    anchors = evidence["vision_grounding"]
    require(anchors["opening_title"] and anchors["yellow_square"] and anchors["graphic_right"],
            "VISION_OUTPUT_NOT_GROUNDED")
    if args.mode == "fake":
        verify_replayed_usage(guard, evidence)

    # The shared Groq quota has a rolling 60-second window. Leave a second
    # of margin for both the app quota transaction and the persistent guard.
    time.sleep(MIN_SPACING_SECONDS)
    text_policy, _ = live_runtime()
    require(_groq_capacity(text_policy, timezone.now()) >= 1, "SYNTHESIS_QUOTA_NOT_AVAILABLE")
    evidence["synthesis_quota_preflight"] = {"available": True, "reserved_tokens": TEXT_RESERVE}
    propose = reverse("ai:video-analysis-propose", kwargs=detail)
    data = {"requirements": REQUIREMENTS, "task_count": 1, "target_deadline": DEADLINE}
    synthesis_key = str(uuid4())
    generated = actor.post(propose, data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key)
    capture_status(evidence, "synthesis", generated)
    proposal = expect(generated, 201, "SYNTHESIS")
    evidence["proposal"] = deepcopy(proposal)
    require(proposal["mode"] == "groq_live" and proposal["provider"] == "groq"
            and proposal["status"] == AiProposal.Status.AVAILABLE and guard.snapshot()["attempt_count"] == 2,
            "SYNTHESIS_PROVENANCE")
    payload = deepcopy(proposal["payload"])
    draft, = payload["tasks"]
    require(draft["proposed_deadline"] == DEADLINE and draft["priority"] in Task.Priority.values
            and draft["parent_ref"] is None and not draft.get("subtasks")
            and not Task.objects.exists() and not TaskAssignment.objects.exists(),
            "DRAFT_CONTRACT")
    evidence["draft_grounding"] = draft_grounding(draft)
    require(all(evidence["draft_grounding"].values()), "SYNTHESIS_OUTPUT_NOT_GROUNDED")
    require(expect(actor.post(propose, data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key), 200,
                   "SYNTHESIS_REPLAY") == proposal
            and guard.snapshot()["attempt_count"] == 2, "SYNTHESIS_REPLAY_DISPATCHED")

    confirm_draft(actor, scope, payload, proposal, guard, evidence)
    evidence["governance"] = dispatch_receipts()
    require(len(evidence["governance"]) == 2
            and all(row["status"] == "SUCCEEDED" and row["usage_status"] == "REPORTED"
                    and row["execution_mode"] == "GROQ_LIVE" and row["billed_cost"] is None
                    and row["accounted_amount"] == Decimal("0") for row in evidence["governance"]),
            "GOVERNANCE_SETTLEMENT")


def verify_vision_settlement(guard, evidence):
    from apps.ai.governance import _rolling_capacity
    from apps.ai.models import AiDispatch
    from apps.ai.video_vision import VISION_IMAGE_TOKENS

    row = AiDispatch.objects.get()
    attempt, = guard.snapshot()["attempts"]
    require(row.feature == AiDispatch.Feature.VIDEO_ANALYSIS
            and row.status == AiDispatch.Status.SUCCEEDED and row.usage_status == AiDispatch.UsageStatus.REPORTED
            and (row.input_tokens, row.output_tokens) == (attempt["input_tokens"], attempt["output_tokens"])
            and row.input_token_limit + row.output_token_limit == VISION_RESERVE
            and row.accounted_amount == Decimal("0") and row.billed_cost is None,
            "VISION_USAGE_SETTLEMENT")
    short_report = row.input_tokens < VISION_IMAGE_TOKENS
    charged_tokens = VISION_RESERVE if short_report else row.input_tokens + row.output_tokens
    shared = AiDispatch.objects.filter(execution_mode=AiDispatch.ExecutionMode.GROQ_LIVE)
    now = row.dispatched_at + timedelta(seconds=1)
    for scope in (shared, shared.filter(model=row.model)):
        require(_rolling_capacity(scope, now, (2, 2, charged_tokens, charged_tokens), 1) == 0
                and _rolling_capacity(scope, now, (2, 2, charged_tokens + 1, charged_tokens + 1), 1) == 1,
                "VISION_USAGE_ROLLING_QUOTA")
    evidence["vision_usage_accounting"] = {
        "input_tokens": row.input_tokens, "output_tokens": row.output_tokens,
        "reserved_tokens": VISION_RESERVE, "rolling_quota_tokens": charged_tokens,
        "below_documented_image_allowance": short_report, "shared_and_model_verified": True,
        "estimated_cost": row.estimated_cost, "billed_cost": row.billed_cost,
    }


def verify_replayed_usage(guard, evidence):
    from apps.ai.governance import _groq_capacity
    from apps.ai.models import AiDispatch
    from apps.ai.video_vision import video_vision_runtime

    row = AiDispatch.objects.get()
    attempt, = guard.snapshot()["attempts"]
    input_tokens, output_tokens = REPLAYED_VISION_USAGE
    require((row.input_tokens, row.output_tokens) == REPLAYED_VISION_USAGE
            and row.input_token_limit + row.output_token_limit == VISION_RESERVE
            and row.usage_status == AiDispatch.UsageStatus.REPORTED
            and row.estimated_cost == Decimal("0.00214640") and row.billed_cost is None
            and (attempt["input_tokens"], attempt["output_tokens"]) == REPLAYED_VISION_USAGE
            and attempt["total_tokens"] == input_tokens + output_tokens and attempt["reasoning_tokens"] is None,
            "REPLAYED_VISION_USAGE_SETTLEMENT")
    policy, _ = video_vision_runtime()
    require(_groq_capacity(policy, row.dispatched_at + timedelta(seconds=1)) == 0
            and _groq_capacity(policy, row.dispatched_at + timedelta(seconds=MIN_SPACING_SECONDS)) == 1,
            "REPLAYED_VISION_QUOTA_HOLD")
    evidence["vision_usage_replay"] = {
        "input_tokens": input_tokens, "output_tokens": output_tokens, "reserved_tokens": VISION_RESERVE,
        "next_vision_within_60s": False, "next_vision_after_61s": True,
        "estimated_cost": row.estimated_cost, "billed_cost": row.billed_cost,
    }


def run_failure(args, guard, evidence, first, upload, actor, upload_key):
    from apps.ai.models import AiProposal
    from apps.tasks.models import Task

    scenarios = {"timeout": (504, "PROVIDER_TIMEOUT"), "rate-limit": (429, "RATE_LIMITED"),
                 "malformed": (502, "INVALID_PROVIDER_RESPONSE")}
    expected_status, expected_code = scenarios[args.fake_scenario]
    require(first.status_code == expected_status and first.data["code"] == expected_code,
            "FAILURE_MAPPING")
    evidence["failure"] = {"http_status": first.status_code, "code": first.data["code"]}
    replay = expect(upload(actor, upload_key), 200, "FAILED_ANALYSIS_REPLAY")
    require(replay["status"] == "FAILED" and not replay["observations"] and not AiProposal.objects.exists()
            and not Task.objects.exists() and guard.snapshot()["attempt_count"] == 1, "FAILED_ANALYSIS_REPLAY_DISPATCHED")
    evidence["governance"] = dispatch_receipts()
    require(len(evidence["governance"]) == 1, "UNEXPECTED_GOVERNANCE_ROWS")


def confirm_draft(actor, scope, payload, proposal, guard, evidence):
    from django.urls import reverse

    from apps.tasks.models import Task, TaskAssignment

    payload["tasks"][0]["estimated_hours"] = "3.25"
    confirmations = {"proposal_revision": proposal["revision"], "confirmed": True, "payload": payload}
    confirm = reverse("ai:proposal-confirm", kwargs={**scope, "proposal_id": proposal["proposal_id"]})
    key = str(uuid4())
    result = actor.post(confirm, confirmations, format="json", HTTP_IDEMPOTENCY_KEY=key)
    capture_status(evidence, "confirm", result)
    expect(result, 201, "CONFIRM")
    row = Task.objects.get()
    task_detail = reverse("tasks:task-detail", kwargs={**scope, "task_id": row.pk})
    reread = expect(actor.get(task_detail), 200, "SAVED_TASK_DETAIL")
    require(row.estimated_hours == Decimal("3.25") and reread["estimated_hours"] == "3.25"
            and row.deadline == datetime.fromisoformat(DEADLINE) and row.parent_id is None
            and row.status == Task.Status.PENDING and not TaskAssignment.objects.exists(),
            "CONFIRMED_TASK_DATA")
    expect(actor.post(confirm, confirmations, format="json", HTTP_IDEMPOTENCY_KEY=key), 200, "CONFIRM_REPLAY")
    require(Task.objects.count() == 1 and guard.snapshot()["attempt_count"] == 2, "CONFIRM_REPLAY_SIDE_EFFECT")
    evidence["confirmed_task"] = {"estimated_hours": "3.25", "title": row.title, "status": row.status,
                                 "deadline": DEADLINE, "assignment_count": 0, "subtask_count": 0,
                                 "task_count": 1, "replayed": True}


def dispatch_receipts():
    from apps.ai.models import AiDispatch

    return list(AiDispatch.objects.order_by("created_at").values(
        "feature", "provider", "model", "status", "usage_status", "execution_mode", "input_token_limit",
        "output_token_limit", "input_tokens", "output_tokens", "estimated_cost", "billed_cost", "accounted_amount",
    ))


def main():
    args = args_for_run()
    evidence = {"window_kind": WINDOW_KIND, "run_id": args.run_id, "mode": args.mode,
                "fake_scenario": args.fake_scenario, "status": "STOPPED"}
    guard = None
    connections = None
    receipt_allowed = False
    try:
        verify_environment(args)
        receipt_allowed = True
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
        import django

        django.setup()
        from django.db import connections as django_connections

        connections = django_connections
        evidence["database"] = verify_django(args)
        guard = ControlledVideoGuard.create(args.ledger, run_id=args.run_id, mode=args.mode,
                                            requirements=REQUIREMENTS, deadline=DEADLINE)
        fake = fake_post(args.fake_scenario) if args.mode == "fake" else None
        key_patch = (patch("apps.ai.live_runtime._groq_api_key", return_value="synthetic-video-fake-only")
                     if fake else nullcontext())
        with key_patch, guard.guarded_transport(fake_post=fake):
            exercise(args, guard, evidence)
        evidence["status"] = "PASS"
    except AcceptanceStop as error:
        evidence["error"] = str(error)
    except Exception as error:
        evidence["error"] = type(error).__name__
    finally:
        if guard is not None:
            guard.seal("finished" if evidence["status"] == "PASS" else "workflow_failed")
            evidence["guard"] = guard.snapshot()
            if "governance" not in evidence:
                try:
                    evidence["governance"] = dispatch_receipts()
                except Exception:
                    evidence["governance_receipt_unavailable"] = True
        if connections is not None:
            connections.close_all()
        if receipt_allowed:
            from django.core.serializers.json import DjangoJSONEncoder

            with args.result.open("x", encoding="utf-8", newline="\n") as output:
                json.dump(redact_receipt(evidence, os.environ.get("GROQ_API_KEY")),
                          output, cls=DjangoJSONEncoder, ensure_ascii=False, indent=2)
                output.write("\n")
                output.flush()
                os.fsync(output.fileno())
    summary = {key: evidence[key] for key in ("run_id", "mode", "fake_scenario", "status", "error") if key in evidence}
    print(json.dumps(summary))
    return 0 if evidence["status"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
