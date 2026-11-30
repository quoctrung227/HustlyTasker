"""Run the paced three-frame acceptance against a disposable Django database."""

import argparse
from contextlib import nullcontext
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
import time
from unittest.mock import patch
from uuid import uuid4

from ai_video_acceptance_guard import CLIP_SHA256, MIN_SPACING_SECONDS, redact_receipt
from ai_video_acceptance_runner import (
    AcceptanceStop,
    DEADLINE,
    DEV_SYSTEM,
    EXPECTED_MEDIA,
    capture_status,
    client_for_actor,
    dispatch_receipts,
    expect,
    require,
    seed_fixture,
    verify_django,
)
from ai_video_multiframe_live_guard import (
    CONTINUATION_WINDOW_KIND, FRAMES, RETEST_WINDOW_KIND, TOTAL_RESERVE, WINDOW_KIND, MultiframeVideoGuard,
)
from ai_video_multiframe_rehearsal import FIXTURE, REQUIREMENTS, ROOT, write_receipt


STAGE = ROOT / ".local_backups" / "HT-AI-MVP-VIDEO-MULTIFRAME-LIVE"
RETEST_STAGE = STAGE.with_name("HT-AI-MVP-VIDEO-PARTIAL-RETEST")
CONTINUATION_STAGE = STAGE.with_name("HT-AI-MVP-VIDEO-FRAME-RETEST")
TESTDATA = ROOT / "backend" / "apps" / "ai" / "testdata"
REPLAY = TESTDATA / "groq_video_multiframe_replay.json"
REPLAY_FIRST = TESTDATA / "groq_video_empty_first_frame.json"
SLOTS = (*FRAMES, "text")
EXPECTED_FRAMES = [{"id": ref, "timestamp_ms": frame[0]} for ref, frame in FRAMES.items()]
REVIEW_TIMEOUT_SECONDS = 180
FAKE_OBSERVATIONS = {
    "F1": [
        {"category": "GRAPHICS", "certainty": "OBSERVED",
         "description": "MỞ ĐẦU, nền teal, hình vuông vàng bên phải."},
        {"category": "TYPOGRAPHY", "certainty": "OBSERVED", "description": "Gạch chân vàng dưới tiêu đề."},
        {"category": "PRODUCTION", "certainty": "OBSERVED",
         "description": "Dùng một lề chung bên trái cho các tiêu đề."},
    ],
    "F2": [
        {"category": "GRAPHICS", "certainty": "OBSERVED",
         "description": "BA BƯỚC, nền xanh đậm, ba thanh san hô."},
        {"category": "PRODUCTION", "certainty": "INFERRED", "description": "Thử thêm bóng đổ cho các thanh."},
        {"category": "TRANSITIONS", "certainty": "OBSERVED", "description": "Hiệu ứng easing giữa hai cảnh."},
    ],
    "F3": [
        {"category": "GRAPHICS", "certainty": "OBSERVED",
         "description": "KẾT THÚC, nền nâu đỏ, khung vuông viền màu ngọc."},
    ],
}
FAKE_DRAFT = {
    "tasks": [{
        "title": "Dựng intro ba cảnh từ video mẫu",
        "description": (
            "Dựng MP4 640×360 dài 6 giây. Cắt thẳng và dùng một lề chung bên trái cho các tiêu đề. "
            "Tham khảo F1 MỞ ĐẦU với hình vuông vàng trên nền teal, F2 BA BƯỚC với ba thanh san hô "
            "trên nền xanh đậm, F3 KẾT THÚC với khung vuông viền màu ngọc trên nền nâu đỏ."
        ),
        "priority": "MEDIUM",
        "estimated_hours": None,
    }],
    "assumptions": [],
    "warnings": ["Chưa xác định chuyển động giữa các mẫu tĩnh."],
}
PARTIAL_DRAFT = {
    "tasks": [{"title": "Dựng intro từ kết quả một phần", "priority": "MEDIUM", "estimated_hours": None,
               "description": "Dựng intro tĩnh MP4 640×360 dài 6 giây. Tham khảo F1 với nền xanh sẫm và điểm nhấn vàng."}],
    "assumptions": [],
    "warnings": ["Chưa đủ căn cứ để mô tả các cảnh còn lại."],
}
PARTIAL_REQUIREMENTS = "Dựng intro tĩnh dài 6 giây, MP4 640×360. Giữ nền xanh sẫm và dùng điểm nhấn vàng."
FIRST_FRAME_PARTIAL_DRAFT = {
    "tasks": [{"title": "Dựng intro từ các khung đã phân tích", "priority": "MEDIUM", "estimated_hours": None,
               "description": ("Dựng intro tĩnh MP4 640×360 dài 6 giây. Tham khảo F2 với ba thanh san hô trên nền xanh đậm và "
                               "F3 với nền nâu đỏ và khung vuông viền màu ngọc.")}],
    "assumptions": [],
    "warnings": ["Chưa đủ căn cứ để mô tả khung đầu."],
}


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("fake", "live"), required=True)
    parser.add_argument("--fake-scenario", choices=("success", "timeout", "rate-limit", "malformed", "replay-partial", "replay-first"),
                        default="success")
    windows = parser.add_mutually_exclusive_group()
    windows.add_argument("--partial-retest", action="store_true")
    windows.add_argument("--frame-retest", action="store_true")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--database", required=True)
    parser.add_argument("--system-id", required=True)
    parser.add_argument("--loopback-port", type=int, required=True)
    parser.add_argument("--live-approval", type=Path)
    return parser.parse_args()


def read_small_receipt(path, failure):
    require(path.resolve() == path and path.is_file() and 0 < path.stat().st_size <= 8192, failure)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (UnicodeError, ValueError):
        raise AcceptanceStop(failure) from None
    require(type(data) is dict, failure)
    return data


def verify_approval(args, run, window_kind):
    if args.mode == "fake":
        require(args.live_approval is None, "REHEARSAL_RECEIVED_LIVE_APPROVAL")
        return

    proof = run / "live-approval.json"
    require(args.live_approval is not None and args.live_approval.resolve() == proof, "LIVE_APPROVAL_PATH")
    latch_name = "frame-retest-live-once.json" if args.frame_retest else (
        "partial-retest-live-once.json" if args.partial_retest else "multiframe-live-once.json"
    )
    latch = read_small_receipt(run.parent / latch_name, "LIVE_LATCH_MISSING")
    require(latch.get("window_kind") == window_kind and latch.get("run_id") == args.run_id
            and latch.get("scenario") == "live", "LIVE_LATCH_SCOPE")
    approval = read_small_receipt(proof, "LIVE_APPROVAL_MISSING")
    flags = ("owner_approved", "free_tier_confirmed", "model_access_confirmed", "quota_confirmed", "rehearsal_verified")
    numbers = {"max_vision_requests": 3, "max_synthesis_requests": 1,
               "min_spacing_seconds": MIN_SPACING_SECONDS, "max_reserved_tokens": TOTAL_RESERVE}
    require(approval == {
        "window_kind": window_kind, "run_id": args.run_id, "system_id": args.system_id, "api_budget_usd": "0",
        **numbers, **dict.fromkeys(flags, True),
    } and all(approval[name] is True for name in flags)
        and all(type(approval[name]) is int for name in numbers), "LIVE_APPROVAL_SCOPE")


def verify_environment(args, window_kind):
    require(re.fullmatch(r"[0-9a-f]{32}", args.run_id) is not None
            and args.database == f"ht_video_acceptance_{args.run_id}"
            and re.fullmatch(r"[0-9]{19}", args.system_id) is not None and args.system_id != DEV_SYSTEM
            and 1024 <= args.loopback_port <= 65535 and args.loopback_port != 5432, "ISOLATED_SCOPE")
    require(os.environ.get("DJANGO_SETTINGS_MODULE") == "config.settings"
            and os.environ.get("DJANGO_ENVIRONMENT") == "development"
            and os.environ.get("POSTGRES_DB") == args.database
            and os.environ.get("POSTGRES_HOST") == "127.0.0.1"
            and os.environ.get("POSTGRES_PORT") == str(args.loopback_port)
            and not any(name in os.environ for name in ("OPENAI_API_KEY", "PGSERVICE")),
            "ISOLATED_PROCESS_ENVIRONMENT")
    require(bool(os.environ.get("GROQ_API_KEY")) == (args.mode == "live")
            and (args.mode == "fake" or args.fake_scenario == "success"), "PROVIDER_PROCESS_ENVIRONMENT")
    stage = CONTINUATION_STAGE if args.frame_retest else RETEST_STAGE if args.partial_retest else STAGE
    mode = "fake-partial" if args.fake_scenario in ("replay-partial", "replay-first") else args.mode
    require(mode != "fake-partial" or args.partial_retest or args.frame_retest, "PARTIAL_REHEARSAL_SCOPE")
    require(args.fake_scenario != "replay-first" or args.frame_retest, "FIRST_FRAME_REHEARSAL_SCOPE")
    run = stage / f"{mode}-{args.run_id}"
    require(run.is_dir() and run.resolve() == run
            and not any((run / name).exists() for name in (
                "result.json", "dispatch-guard.sqlite3", "review-ready.json", "manager-review.json",
            )), "FRESH_RUN_RECEIPT")
    require(FIXTURE.is_file() and FIXTURE.stat().st_size == 16477
            and sha256(FIXTURE.read_bytes()).hexdigest() == CLIP_SHA256, "SYNTHETIC_CLIP_HASH")
    verify_approval(args, run, window_kind)
    return run


def fake_post(scenario):
    from apps.ai.groq_adapter import GroqTransportResponse

    replay = json.loads(REPLAY.read_text(encoding="utf-8")) if scenario == "replay-partial" else None
    first_frame = json.loads(REPLAY_FIRST.read_text(encoding="utf-8")) if scenario == "replay-first" else None
    usage = {"F1": (880, 279), "F2": (883, 169), "F3": (883, 43)}

    def send(_transport, *, body, **_kwargs):
        wire = json.loads(body)
        vision = wire["response_format"]["json_schema"]["name"] == "hustlytasker_video_frame_v1"
        if vision and scenario == "timeout":
            raise TimeoutError()
        if vision and scenario == "rate-limit":
            return GroqTransportResponse(429, b"", "61")
        if vision:
            frame = json.loads(wire["messages"][-1]["content"][0]["text"])
            ref = frame["frame_id"]
            answer = replay[ref] if replay is not None else {**frame, "observations": FAKE_OBSERVATIONS[ref]}
            tokens = usage[ref] if replay is not None else (908, 303)
            if first_frame is not None and ref == "F1":
                answer, tokens = first_frame, (886, 21)
        else:
            answer = (FIRST_FRAME_PARTIAL_DRAFT if first_frame is not None else
                      PARTIAL_DRAFT if replay is not None else FAKE_DRAFT)
            tokens = (726, 220)
        content = "Invalid JSON" if vision and scenario == "malformed" else json.dumps(answer, ensure_ascii=False)
        envelope = {
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": content}}],
            "usage": {"prompt_tokens": tokens[0], "completion_tokens": tokens[1], "total_tokens": sum(tokens)},
        }
        return GroqTransportResponse(200, json.dumps(envelope, ensure_ascii=False).encode())

    return send


def pace_dispatch(policy, last_attempt):
    from django.utils import timezone

    from apps.ai.governance import _groq_capacity

    if last_attempt is not None:
        time.sleep(max(0, last_attempt + MIN_SPACING_SECONDS - time.monotonic()))
    require(_groq_capacity(policy, timezone.now()) >= 1, "INSUFFICIENT_ROLLING_QUOTA")


def review_analysis(args, run, analysis, guard, evidence):
    from apps.ai.video_quality import is_observed, is_suggestion

    identity = {"window_kind": guard.window_kind, "run_id": args.run_id, "analysis_id": analysis["id"]}
    observations = analysis["observations"]
    partial = analysis.get("partial")
    observed = {idx for idx, item in enumerate(observations) if is_observed(item)}
    suggestions = {idx for idx, item in enumerate(observations) if is_suggestion(item)}
    review_ready = {
        **identity,
        "metadata": analysis["metadata"],
        "frames": analysis["frames"],
        "partial": partial,
        "observations": [
            {"index": idx, **item, "eligible_observation": idx in observed, "eligible_production": idx in suggestions}
            for idx, item in enumerate(observations)
        ],
        "governance": dispatch_receipts(),
        "guard": guard.snapshot(),
    }
    write_receipt(run / "review-ready.json", redact_receipt(review_ready, os.environ.get("GROQ_API_KEY")))
    reviewable_window = args.partial_retest or args.frame_retest
    require(bool(observed) if reviewable_window else suggestions and len(observed) >= 4,
            "INSUFFICIENT_REVIEWABLE_FINDINGS")
    decision = run / "manager-review.json"
    if args.mode == "fake":
        review = {**identity, "status": "APPROVED", "observation_indices": [0, 3, 6],
                  "approved_suggestions": [2], "requirements": REQUIREMENTS}
        if partial:
            review.update(observation_indices=[4], approved_suggestions=[], requirements=PARTIAL_REQUIREMENTS,
                          accept_partial=True)
        if args.fake_scenario == "replay-first":
            review.update(observation_indices=[0, 3], approved_suggestions=[], accept_partial=True,
                          requirements="Dựng intro tĩnh dài 6 giây, MP4 640×360.")
        write_receipt(decision, review)
    deadline = time.monotonic() + REVIEW_TIMEOUT_SECONDS
    while not decision.exists() and time.monotonic() < deadline:
        time.sleep(0.5)
    review = read_small_receipt(decision, "MANAGER_REVIEW_TIMEOUT_OR_MISSING")
    require(all(review.get(name) == value for name, value in identity.items()), "MANAGER_REVIEW_SCOPE")
    keys = {
        *identity, "status", "observation_indices", "approved_suggestions", "requirements",
    }
    if partial:
        keys.add("accept_partial")
    require(review.get("status") == "APPROVED" and set(review) == keys
            and (not partial or review["accept_partial"] is True), "MANAGER_REVIEW_DECLINED_OR_INVALID")
    kept, approvals, brief = (review[name] for name in ("observation_indices", "approved_suggestions", "requirements"))
    require(type(kept) is list and all(type(idx) is int for idx in kept)
            and bool(kept) and len(set(kept)) == len(kept) and set(kept) <= observed
            and (reviewable_window or set(kept) < observed), "MANAGER_REVIEW_RETENTION")
    findings = [observations[idx] for idx in kept]
    require(partial or {ref for item in findings for ref in item["frame_ids"]} == set(FRAMES),
            "MANAGER_REVIEW_FRAME_COVERAGE")
    require(type(approvals) is list and len(approvals) in ((0, 1) if reviewable_window else (1,))
            and all(type(index) is int and index in suggestions for index in approvals), "MANAGER_REVIEW_PRODUCTION_APPROVAL")
    require(type(brief) is str and brief.strip() == brief and 1 <= len(brief) <= 1200, "MANAGER_REVIEW_BRIEF")
    dropped = sorted(observed - set(kept))
    evidence["manager_review"] = {**review, "removed_observation_indices": dropped}
    payload = {"observations": findings, "approved_suggestions": approvals, "requirements": brief,
               "task_count": 1, "target_deadline": DEADLINE}
    if partial:
        payload["accept_partial"] = True
    return payload, observations[dropped[0]] if dropped else None


def confirm(client, scope, proposal, guard, evidence):
    from django.urls import reverse

    from apps.tasks.models import Task, TaskAssignment

    draft, = proposal["payload"]["tasks"]
    require(draft["parent_ref"] is None and not Task.objects.exists(), "TASK_BEFORE_CONFIRMATION")
    original_estimate = draft["estimated_hours"]
    payload = {**proposal["payload"], "tasks": [{**draft, "estimated_hours": "3.25"}]}
    path = reverse("ai:proposal-confirm", kwargs={**scope, "proposal_id": proposal["proposal_id"]})
    confirmation = {"proposal_revision": proposal["revision"], "confirmed": True, "payload": payload}
    key = str(uuid4())
    attempts = guard.snapshot()["attempt_count"]
    response = client.post(path, confirmation, format="json", HTTP_IDEMPOTENCY_KEY=key)
    capture_status(evidence, "confirm", response)
    expect(response, 201, "CONFIRM")
    expect(client.post(path, confirmation, format="json", HTTP_IDEMPOTENCY_KEY=key), 200, "CONFIRM_REPLAY")
    task = Task.objects.get()
    detail = reverse("tasks:task-detail", kwargs={**scope, "task_id": task.pk})
    reread = expect(client.get(detail), 200, "TASK_READBACK")
    require(task.parent_id is None and task.estimated_hours == Decimal("3.25") and task.status == Task.Status.PENDING
            and task.deadline == datetime.fromisoformat(DEADLINE) and not TaskAssignment.objects.exists()
            and reread["estimated_hours"] == "3.25" and guard.snapshot()["attempt_count"] == attempts,
            "TASK_CONFIRMATION_PERSISTENCE")
    evidence["confirmed_task"] = {
        "estimated_hours": "3.25", "provider_estimated_hours": original_estimate,
        "title": task.title, "status": task.status, "deadline": DEADLINE, "assignment_count": 0, "task_count": 1,
        "subtask_count": 0, "idempotent_replay": True,
    }


def exercise(args, run, guard, evidence):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.test import override_settings
    from django.urls import reverse

    from apps.ai import governance, video_media
    from apps.ai.durable_services import _key_digest
    from apps.ai.errors import AIError, ErrorCode
    from apps.ai.live_runtime import live_runtime
    from apps.ai.models import AiDispatch, AiProposal, AiVideoAnalysis
    from apps.ai.video_services import _synthesis_request
    from apps.tasks.models import Task

    real_prepare = video_media.prepare_video
    real_execute = governance.execute_video_frame
    last_attempt = None

    def prepare(upload, *, max_frames):
        require(max_frames == 1, "EXPECTED_SINGLE_FRAME_BUDGET_PER_WINDOW")
        return real_prepare(upload, max_frames=len(FRAMES))

    def execute(**kwargs):
        nonlocal last_attempt
        pace_dispatch(kwargs["policy"], last_attempt)
        try:
            return real_execute(**kwargs)
        except AIError as error:
            if args.frame_retest and error.code == ErrorCode.INVALID_PROVIDER_RESPONSE:
                # This exact key belongs to the one attempted frame. Scope and
                # reconciliation are checked before opening any further slot.
                dispatch = AiDispatch.objects.filter(
                    actor=kwargs["actor"], profile_id=kwargs["profile_id"], workspace_id=kwargs["workspace_id"],
                    key_digest=_key_digest(kwargs["idempotency_key"]), feature="video_analysis", execution_mode="GROQ_LIVE",
                ).values("feature", "status", "usage_status", "provider", "model", "error_code", "billed_cost",
                         "accounted_amount", "input_tokens", "output_tokens", "input_token_limit", "output_token_limit").first()
                if dispatch is not None and dispatch["status"] == "RECONCILED":
                    guard.record_accounted_content_failure(kwargs["request"].frame_id, dispatch)
            raise
        finally:
            # Spacing from the end of the preceding call is conservative.
            last_attempt = time.monotonic()

    email, password, scope = seed_fixture()
    client = client_for_actor(email, password)
    upload_path = reverse("ai:video-analysis-list", kwargs=scope)
    upload_key = str(uuid4())

    def upload():
        return client.post(upload_path, {
            "video": SimpleUploadedFile("synthetic-video.mp4", FIXTURE.read_bytes(), content_type="video/mp4"),
            "share_consent": "true",
        }, format="multipart", HTTP_IDEMPOTENCY_KEY=upload_key)

    # Expand only the pinned fixture's sample selection. Quota checks and the
    # governance execution path still run before each of the three dispatches.
    with (override_settings(AI_VIDEO_MAX_FRAMES=len(FRAMES)),
          patch.object(video_media, "prepare_video", prepare),
          patch.object(governance, "execute_video_frame", execute)):
        response = upload()
        capture_status(evidence, "analysis", response)
        analysis = expect(response, 201, "THREE_FRAME_ANALYSIS")
        evidence["analysis"] = analysis
        partial = analysis.get("partial")
        attempts = guard.snapshot()["attempts"]
        frame_attempts = len(attempts)
        require(tuple(attempt["slot"] for attempt in attempts) == tuple(FRAMES)[:frame_attempts]
                and (not args.frame_retest or frame_attempts == len(FRAMES))
                and all(attempt["state"] in ("validated", "failed") for attempt in attempts),
                "EXPECTED_SETTLED_VISION_SLOTS")
        successful = [{"id": item["slot"], "timestamp_ms": item["timestamp_ms"]}
                      for item in attempts if item["state"] == "validated"]
        failures = [{"id": item["slot"], "timestamp_ms": item["timestamp_ms"], "error_code": item["error_code"]}
                    for item in attempts if item["state"] == "failed"]
        require(all(analysis["metadata"].get(name) == val for name, val in EXPECTED_MEDIA.items())
                and analysis["frames"] == successful, "EXPECTED_FRAME_RESULT")
        if partial:
            require((args.partial_retest or args.frame_retest) and analysis["status"] == "PARTIAL"
                    and successful and failures and all(item["error_code"] == "INVALID_PROVIDER_RESPONSE" for item in failures),
                    "UNEXPECTED_PARTIAL_FAILURE")
            expected_partial = {"expected_frames": len(FRAMES), "failed_frame": failures[0]}
            if len(failures) > 1:
                expected_partial["failed_frames"] = failures
            require(partial == expected_partial, "PARTIAL_FAILURE_PROVENANCE")
        else:
            require(analysis["status"] == "SUCCEEDED" and successful == EXPECTED_FRAMES, "EXACT_THREE_FRAME_RESULT")
        if args.fake_scenario == "replay-partial":
            require(successful == EXPECTED_FRAMES[:2] and failures[0]["id"] == "F3", "REAL_F3_REPLAY_NOT_PRESERVED")
        if args.fake_scenario == "replay-first":
            require(successful == EXPECTED_FRAMES[1:] and failures[0]["id"] == "F1", "REAL_F1_REPLAY_NOT_PRESERVED")
        require(expect(upload(), 200, "UPLOAD_REPLAY") == analysis and guard.snapshot()["attempt_count"] == frame_attempts,
                "UPLOAD_REPLAY_ADDED_DISPATCH")
        require(not Task.objects.exists() and not AiProposal.objects.exists(), "TASK_OR_DRAFT_BEFORE_SYNTHESIS")
        rows = dispatch_receipts()
        vision_statuses = [AiDispatch.Status.SUCCEEDED if a["state"] == "validated" else AiDispatch.Status.RECONCILED
                           for a in attempts]
        require(len(rows) == frame_attempts and [row["status"] for row in rows] == vision_statuses
                and all(ledger["usage_status"] == "REPORTED" and ledger["input_tokens"] == attempt["input_tokens"]
                        and ledger["output_tokens"] == attempt["output_tokens"]
                        for ledger, attempt in zip(rows, attempts)), "VISION_USAGE_NOT_SETTLED")

        data, dropped = review_analysis(args, run, analysis, guard, evidence)
        path = reverse("ai:video-analysis-propose", kwargs={**scope, "analysis_id": analysis["id"]})
        key = str(uuid4())
        if partial:
            without_consent = {name: value for name, value in data.items() if name != "accept_partial"}
            rejected = client.post(path, without_consent, format="json", HTTP_IDEMPOTENCY_KEY=key)
            capture_status(evidence, "no_consent", rejected)
            require(rejected.status_code == 400 and guard.snapshot()["attempt_count"] == frame_attempts
                    and not AiProposal.objects.exists(), "PARTIAL_CONSENT_REQUIRED")
        expected, _ = _synthesis_request(AiVideoAnalysis.objects.get(pk=analysis["id"]), data)
        guard.authorize_synthesis(expected.data, dropped=dropped, accept_partial=bool(partial))
        text_policy, _ = live_runtime()
        pace_dispatch(text_policy, last_attempt)
        response = client.post(path, data, format="json", HTTP_IDEMPOTENCY_KEY=key)
        capture_status(evidence, "synthesis", response)
        proposal = expect(response, 201, "THREE_FRAME_SYNTHESIS")
        evidence["proposal"] = proposal
        require(expect(client.post(path, data, format="json", HTTP_IDEMPOTENCY_KEY=key), 200, "SYNTHESIS_REPLAY")
                == proposal, "SYNTHESIS_REPLAY_DIFFERS")
        confirm(client, scope, proposal, guard, evidence)

    rows = dispatch_receipts()
    snapshot = guard.snapshot()
    expected_slots = (*SLOTS[:frame_attempts], "text")
    expected_states = [*vision_statuses, AiDispatch.Status.SUCCEEDED]
    reserve = 4608 * frame_attempts + 5120
    require(tuple(item["slot"] for item in snapshot["attempts"]) == expected_slots
            and snapshot["reserved_tokens"] == reserve and len(rows) == len(expected_slots)
            and [item["status"] for item in rows] == expected_states
            and all(
                    item["usage_status"] == AiDispatch.UsageStatus.REPORTED
                    and item["billed_cost"] is None and item["accounted_amount"] == 0 for item in rows)
            and sum(item["input_token_limit"] + item["output_token_limit"] for item in rows) == reserve,
            "DISPATCH_ACCOUNTING")
    evidence["governance"] = rows


def main():
    args = parse_args()
    window_kind = CONTINUATION_WINDOW_KIND if args.frame_retest else RETEST_WINDOW_KIND if args.partial_retest else WINDOW_KIND
    evidence = {"window_kind": window_kind, "run_id": args.run_id, "mode": args.mode,
                "fake_scenario": args.fake_scenario, "status": "STOPPED", "runtime_tpm": 6000}
    run = guard = connections = None
    try:
        run = verify_environment(args, window_kind)
        sys.path.insert(0, str(ROOT / "backend"))
        import django

        django.setup()
        from django.db import connections as django_connections

        connections = django_connections
        evidence["database"] = verify_django(args)
        guard = MultiframeVideoGuard.create(run, run_id=args.run_id, mode=args.mode, deadline=DEADLINE,
                                           partial_window=args.partial_retest, continuation_window=args.frame_retest)
        fake = fake_post(args.fake_scenario) if args.mode == "fake" else None
        key_patch = (patch("apps.ai.live_runtime._groq_api_key", return_value="synthetic-video-fake-only")
                     if fake else nullcontext())
        with key_patch, guard.guarded_transport(fake_post=fake):
            exercise(args, run, guard, evidence)
        evidence["status"] = "PARTIAL" if evidence["analysis"]["status"] == "PARTIAL" else "PASS"
    except AcceptanceStop as error:
        evidence["error"] = str(error)
    except Exception as error:
        evidence["error"] = type(error).__name__
    finally:
        if guard is not None:
            guard.seal("finished" if evidence["status"] in ("PASS", "PARTIAL") else "workflow_failed")
            evidence["guard"] = guard.snapshot()
            if "governance" not in evidence:
                try:
                    evidence["governance"] = dispatch_receipts()
                except Exception:
                    evidence["governance_receipt_unavailable"] = True
        if connections is not None:
            connections.close_all()
        if run:
            write_receipt(run / "result.json", redact_receipt(evidence, os.environ.get("GROQ_API_KEY")))
    print(json.dumps({name: evidence[name] for name in ("status", "error") if name in evidence}))
    return 0 if evidence["status"] in ("PASS", "PARTIAL") else 2


if __name__ == "__main__":
    sys.exit(main())
