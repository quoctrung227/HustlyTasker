"""Run the paced three-frame acceptance against a disposable Django database."""

import argparse
from contextlib import contextmanager, nullcontext
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import socket
import sys
import time
from unittest.mock import patch
from uuid import uuid4

from ai_video_acceptance_guard import (
    CLIP_SHA256, GROQ_ENDPOINT, MIN_SPACING_SECONDS, TEXT_MODEL, TEXT_RESERVE,
    VISION_MODEL, VISION_RESERVE, redact_receipt,
)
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
from ai_video_multiframe_live_guard import FRAMES, TOTAL_RESERVE, WINDOW_KIND, MultiframeVideoGuard
from ai_video_multiframe_rehearsal import FIXTURE, REQUIREMENTS, ROOT, write_receipt


STAGE = ROOT / ".local_backups" / "HT-AI-MVP-VIDEO-MULTIFRAME-V2"
LIVE_LATCH = "multiframe-v2-live-once.json"
TESTDATA = ROOT / "backend" / "apps" / "ai" / "testdata"
REPLAY = TESTDATA / "groq_video_multiframe_replay.json"
REPLAY_FIRST = TESTDATA / "groq_video_empty_first_frame.json"
REVIEW_TIMEOUT_SECONDS = 180
RUNTIME_TPM = 6000
FRAME_SCENARIOS = {
    # Reuse the real, sanitized empty-first receipt and exercise a blank sibling.
    "success": {},
    "partial-f1": {"F1": "no_evidence"},
    "partial-f2": {"F2": "content_error"},
    "partial-f3": {"F3": "content_error"},
    "partial-two": {"F1": "no_evidence", "F3": "no_evidence"},
    "all-empty": dict.fromkeys(FRAMES, "no_evidence"),
    "malformed": dict.fromkeys(FRAMES, "content_error"),
    "replay-partial": {"F3": "content_error"},
    "replay-first": {"F1": "no_evidence"},
}
HARD_FAILURES = {
    "timeout": (504, "PROVIDER_TIMEOUT"),
    "rate-limit": (429, "RATE_LIMITED"),
    "auth": (503, "PROVIDER_UNAVAILABLE"),
    "invalid-usage": (502, "INVALID_PROVIDER_RESPONSE"),
}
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
PARTIAL_REQUIREMENTS = "Dựng MP4 640×360 dài 6 giây. Giữ bố cục đã duyệt."


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("fake", "live"), required=True)
    parser.add_argument("--fake-scenario", choices=(*FRAME_SCENARIOS, *HARD_FAILURES),
                        default="success")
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


def verify_approval(args, run):
    scenario = args.fake_scenario if args.mode == "fake" else "live"
    latch_path = run / "rehearsal-once.json" if args.mode == "fake" else STAGE / LIVE_LATCH
    latch = read_small_receipt(latch_path, "WINDOW_LATCH_MISSING")
    expected_latch = {
        "window_kind": WINDOW_KIND, "run_id": args.run_id, "mode": args.mode,
        "scenario": scenario, "system_id": args.system_id,
    }
    if args.mode == "fake":
        require(latch == expected_latch, "WINDOW_LATCH_SCOPE")
        require(args.live_approval is None, "REHEARSAL_RECEIVED_LIVE_APPROVAL")
        return

    proof = run / "live-approval.json"
    require(args.live_approval is not None and args.live_approval.resolve() == proof, "LIVE_APPROVAL_PATH")
    approval = read_small_receipt(proof, "LIVE_APPROVAL_MISSING")
    flags = ("owner_approved", "free_tier_confirmed", "model_access_confirmed", "quota_confirmed",
             "rehearsal_verified", "no_concurrent_usage_confirmed")
    numbers = {"max_vision_requests": 3, "max_synthesis_requests": 1,
               "min_spacing_seconds": MIN_SPACING_SECONDS, "max_reserved_tokens": TOTAL_RESERVE,
               "runtime_tpm": RUNTIME_TPM}
    paths = {
        "guard_sha256": ROOT / "scripts" / "ai_video_multiframe_live_guard.py",
        "runner_sha256": Path(__file__).resolve(),
        "launcher_sha256": ROOT / "scripts" / "run-ai-video-multiframe-live-v2.ps1",
    }
    pins = {key: sha256(path.read_bytes()).hexdigest() for key, path in paths.items()}
    input_digest = approval.get("input_sha256")
    require(type(input_digest) is str and re.fullmatch(r"[0-9a-f]{64}", input_digest), "LIVE_INPUT_PIN")
    require(latch == {**expected_latch, "input_sha256": input_digest}, "WINDOW_LATCH_SCOPE")
    require(approval == {
        "window_kind": WINDOW_KIND, "run_id": args.run_id, "system_id": args.system_id, "api_budget_usd": "0",
        "fixture_sha256": CLIP_SHA256, "model_vision": VISION_MODEL, "model_synthesis": TEXT_MODEL,
        "input_sha256": input_digest, **pins, **numbers, **dict.fromkeys(flags, True),
    } and all(approval[name] is True for name in flags)
        and all(type(approval[name]) is int for name in numbers), "LIVE_APPROVAL_SCOPE")


def verify_environment(args):
    require(re.fullmatch(r"[0-9a-f]{32}", args.run_id) is not None
            and args.database == f"ht_video_acceptance_{args.run_id}"
            and re.fullmatch(r"[0-9]{19}", args.system_id) is not None and args.system_id != DEV_SYSTEM
            and 1024 <= args.loopback_port <= 65535 and args.loopback_port != 5432, "ISOLATED_SCOPE")
    require(os.environ.get("DJANGO_SETTINGS_MODULE") == "config.settings"
            and os.environ.get("DJANGO_ENVIRONMENT") == "development"
            and os.environ.get("POSTGRES_DB") == args.database
            and os.environ.get("POSTGRES_HOST") == "127.0.0.1"
            and os.environ.get("POSTGRES_PORT") == str(args.loopback_port)
            and not any(name in os.environ for name in (
                "OPENAI_API_KEY", "PGSERVICE", "PGSERVICEFILE", "PGHOSTADDR",
            )),
            "ISOLATED_PROCESS_ENVIRONMENT")
    require(("GROQ_API_KEY" not in os.environ if args.mode == "fake" else
             bool(os.environ.get("GROQ_API_KEY")) and args.fake_scenario == "success"),
            "PROVIDER_PROCESS_ENVIRONMENT")
    run = STAGE / f"{args.mode}-{args.run_id}"
    require(run.is_dir() and run.resolve() == run
            and not any((run / name).exists() for name in (
                "result.json", "dispatch-guard.sqlite3", "review-ready.json", "manager-review.json",
            )) and not any(run.glob("provider-response-*.json")), "FRESH_RUN_RECEIPT")
    require(FIXTURE.is_file() and FIXTURE.stat().st_size == 16477
            and sha256(FIXTURE.read_bytes()).hexdigest() == CLIP_SHA256, "SYNTHETIC_CLIP_HASH")
    verify_approval(args, run)
    return run


@contextmanager
def rehearsal_egress(port):
    """Permit only the owned PostgreSQL loopback target in Python."""
    allowed = ("127.0.0.1", port)
    connect, connect_ex, resolve = socket.socket.connect, socket.socket.connect_ex, socket.getaddrinfo

    def guarded_connect(sock, address):
        require(sock.family == socket.AF_INET and address == allowed, "REHEARSAL_EGRESS_REFUSED")
        return connect(sock, address)

    def guarded_connect_ex(sock, address):
        require(sock.family == socket.AF_INET and address == allowed, "REHEARSAL_EGRESS_REFUSED")
        return connect_ex(sock, address)

    def guarded_resolve(host, service, *args, **kwargs):
        require((host, service) == allowed, "REHEARSAL_EGRESS_REFUSED")
        return resolve(host, service, *args, **kwargs)

    def deny(*args, **kwargs):
        raise AcceptanceStop("REHEARSAL_EGRESS_REFUSED")

    with (patch.object(socket.socket, "connect", guarded_connect),
          patch.object(socket.socket, "connect_ex", guarded_connect_ex),
          patch.object(socket, "getaddrinfo", guarded_resolve),
          patch.object(socket, "gethostbyname", deny),
          patch.object(socket, "gethostbyname_ex", deny),
          patch.object(socket, "gethostbyaddr", deny),
          patch.object(socket.socket, "sendto", deny)):
        # The DNS probe is rejected before the resolver. The direct-IP
        # probe reaches the socket restriction without looking up a host.
        with (socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe,
              socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp):
            for action in (lambda: socket.getaddrinfo("api.groq.com", 443),
                           lambda: probe.connect(("203.0.113.1", 443)),
                           lambda: probe.connect_ex(("203.0.113.1", 443)),
                           lambda: udp.sendto(b"synthetic", ("203.0.113.1", 53))):
                try:
                    action()
                except AcceptanceStop as error:
                    require(str(error) == "REHEARSAL_EGRESS_REFUSED", "REHEARSAL_EGRESS_PROBE")
                else:
                    raise AcceptanceStop("REHEARSAL_EGRESS_PROBE")
        yield


class RehearsalClock:
    """Advance both the guard's durable clock and Django's quota clock."""

    def __init__(self):
        self.start = datetime.now(timezone.utc)
        self.seconds = 0

    def now(self):
        return self.start + timedelta(seconds=self.seconds)

    def epoch(self):
        return self.now().timestamp()

    def guard_time(self):
        return self.epoch(), self.seconds

    def pace(self):
        self.seconds += MIN_SPACING_SECONDS


def fake_text_answer(wire):
    schema = wire["response_format"]["json_schema"]["schema"]
    choices = schema["properties"]["tasks"]["items"]["properties"]["completion_refs"]["items"]["enum"]
    data = json.loads(wire["messages"][-1]["content"])
    identifiers = [f"O{position}" for position in range(1, len(data["observations"]) + 1)]
    production = [f"P{position}" for position in range(1, len(data["approved"]) + 1)]
    require(identifiers and choices == [*identifiers, *production, "MANAGER", "MEDIA"],
            "FAKE_SYNTHESIS_REFERENCE_ENUM")
    selected = [identifiers[0], *production, "MANAGER", "MEDIA"]
    return {
        "tasks": [{
            "title": "Dựng intro từ bố cục đã duyệt",
            "description": "Dựng MP4 640×360 dài 6 giây. Tham khảo bố cục " + " và ".join(data["frames"]) + ".",
            "priority": "MEDIUM",
            "estimated_hours": None,
            "completion_refs": selected,
        }],
        "assumptions": [],
        "warnings": ["Chưa xác định chuyển động giữa các mẫu tĩnh."],
    }


class FakeTransport:
    """Synthetic responses only after the application reserved the actual slot."""

    def __init__(self, scenario):
        self.scenario = scenario
        self.count = 0
        self.replay = json.loads(REPLAY.read_text(encoding="utf-8")) if scenario == "replay-partial" else None
        self.first = (json.loads(REPLAY_FIRST.read_text(encoding="utf-8"))
                      if scenario in ("partial-f1", "replay-first") else None)

    def vision_answer(self, frame):
        ref = frame["frame_id"]
        if self.replay is not None:
            return self.replay[ref], {"F1": (880, 279), "F2": (883, 169), "F3": (883, 43)}[ref]
        if self.first is not None and ref == "F1":
            return self.first, (886, 21)
        outcome = FRAME_SCENARIOS.get(self.scenario, {}).get(ref)
        if outcome == "no_evidence":
            return {**frame, "observations": []}, (886, 21)
        if outcome == "content_error":
            if ref == "F3" and self.scenario == "partial-f3":
                return {**frame, "observations": [{"category": "VERIFY", "certainty": "UNKNOWN",
                                                   "description": ""}]}, (883, 43)
            return "Invalid JSON", (908, 303)
        findings = FAKE_OBSERVATIONS[ref]
        if self.scenario == "partial-f1" and ref == "F2":
            findings = [*findings, {"category": "VERIFY", "certainty": "UNKNOWN", "description": ""}]
        return {**frame, "observations": findings}, (908, 303)

    def post(self, _transport, *, url, body, **_kwargs):
        from apps.ai.groq_adapter import GroqTransportResponse
        from apps.ai.models import AiBudgetBucket, AiDispatch, AiDispatchReservation
        from apps.ai.video_quality import VIDEO_PLAN_SCHEMA_NAME

        self.count += 1
        require(url == GROQ_ENDPOINT, "FAKE_ENDPOINT")
        wire = json.loads(body)
        schema_name = wire["response_format"]["json_schema"]["name"]
        vision = schema_name == "hustlytasker_video_frame_v1"
        require(vision or schema_name == VIDEO_PLAN_SCHEMA_NAME, "FAKE_SCHEMA")
        dispatch = AiDispatch.objects.get(status=AiDispatch.Status.DISPATCHING)
        expected_model = VISION_MODEL if vision else TEXT_MODEL
        reserve = VISION_RESERVE if vision else TEXT_RESERVE
        holds = set(dispatch.reservations.values_list("bucket__scope", "status"))
        require(dispatch.model == expected_model == wire["model"]
                and dispatch.execution_mode == "GROQ_LIVE"
                and dispatch.input_token_limit + dispatch.output_token_limit == reserve
                and holds == {(scope, AiDispatchReservation.Status.HELD) for scope in AiBudgetBucket.Scope.values},
                "RESERVATION_BEFORE_FAKE_SEND")
        if vision and self.scenario == "timeout":
            raise TimeoutError()
        if vision and self.scenario == "rate-limit":
            return GroqTransportResponse(429, b"", "61")
        if vision and self.scenario == "auth":
            return GroqTransportResponse(401, b"")
        if vision:
            frame = json.loads(wire["messages"][-1]["content"][0]["text"])
            answer, tokens = self.vision_answer(frame)
        else:
            answer, tokens = fake_text_answer(wire), (726, 220)
        content = answer if isinstance(answer, str) else json.dumps(answer, ensure_ascii=False)
        total = sum(tokens) + int(vision and self.scenario == "invalid-usage")
        envelope = {
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": content}}],
            "usage": {"prompt_tokens": tokens[0], "completion_tokens": tokens[1], "total_tokens": total},
        }
        return GroqTransportResponse(200, json.dumps(envelope, ensure_ascii=False).encode())


def pace_dispatch(policy, last_attempt, clock):
    from django.utils import timezone as django_timezone

    from apps.ai.governance import _groq_capacity

    if last_attempt is not None:
        if clock is None:
            time.sleep(max(0, last_attempt + MIN_SPACING_SECONDS - time.monotonic()))
        else:
            clock.pace()
    require(_groq_capacity(policy, django_timezone.now()) == 1, "EXPECTED_SINGLE_ROLLING_SLOT")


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
        "no_evidence_frames": analysis.get("no_evidence_frames", []),
        "observations": [
            {"index": idx, **item, "eligible_observation": idx in observed, "eligible_production": idx in suggestions}
            for idx, item in enumerate(observations)
        ],
        "governance": dispatch_receipts(),
        "guard": guard.snapshot(),
    }
    write_receipt(run / "review-ready.json", redact_receipt(review_ready, os.environ.get("GROQ_API_KEY")))
    require(observed, "INSUFFICIENT_REVIEWABLE_FINDINGS")
    decision = run / "manager-review.json"
    if args.mode == "fake":
        kept = []
        selected_frames = set()
        for index in sorted(observed):
            frames = set(observations[index]["frame_ids"])
            # The full rehearsal intentionally deselects a whole frame.
            if not frames & selected_frames and (args.fake_scenario != "success" or "F2" not in frames):
                kept.append(index)
                selected_frames.update(frames)
        candidates = [idx for idx in sorted(suggestions) if set(observations[idx]["frame_ids"]) <= selected_frames]
        review = {**identity, "status": "APPROVED", "observation_indices": kept,
                  "approved_suggestions": candidates[:1], "requirements": REQUIREMENTS}
        if partial:
            review.update(requirements=PARTIAL_REQUIREMENTS, accept_partial=True)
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
            and bool(kept) and len(set(kept)) == len(kept) and set(kept) <= observed, "MANAGER_REVIEW_RETENTION")
    findings = [observations[idx] for idx in kept]
    require(type(approvals) is list and len(approvals) <= 1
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
    from django.apps import apps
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
            and not any(model._meta.model_name == "project" and model._default_manager.exists()
                        for model in apps.get_models())
            and task.description == draft["description"]
            and reread["estimated_hours"] == "3.25" and guard.snapshot()["attempt_count"] == attempts,
            "TASK_CONFIRMATION_PERSISTENCE")
    evidence["confirmed_task"] = {
        "estimated_hours": "3.25", "provider_estimated_hours": original_estimate,
        "title": task.title, "status": task.status, "deadline": DEADLINE, "assignment_count": 0, "task_count": 1,
        "subtask_count": 0, "project_count": 0, "idempotent_replay": True,
    }


def verify_accounting(guard, evidence, slots, *, hard_error=None):
    from apps.ai.models import AiBudgetBucket, AiDispatch, AiDispatchReservation

    rows = dispatch_receipts()
    snapshot = guard.snapshot()
    attempts = snapshot["attempts"]
    reserve = sum(TEXT_RESERVE if slot == "text" else VISION_RESERVE for slot in slots)
    require(tuple(attempt["slot"] for attempt in attempts) == tuple(slots)
            and snapshot["reserved_tokens"] == reserve and len(rows) == len(slots)
            and sum(row["input_token_limit"] + row["output_token_limit"] for row in rows) == reserve
            and all(row["execution_mode"] == "GROQ_LIVE" and row["billed_cost"] is None for row in rows),
            "DISPATCH_ACCOUNTING_SCOPE")
    holds = list(AiDispatchReservation.objects.values_list("status", "settled_amount"))
    buckets = set(AiBudgetBucket.objects.values_list("scope", "active_count", "request_count"))
    if hard_error:
        row = AiDispatch.objects.get()
        require(row.status == AiDispatch.Status.OUTCOME_UNKNOWN and row.error_code == hard_error
                and row.usage_status == AiDispatch.UsageStatus.UNKNOWN
                and row.input_tokens is None and row.output_tokens is None
                and attempts[0]["outcome"] == "terminal_error", "UNKNOWN_PROVIDER_USAGE")
        require(holds == [(AiDispatchReservation.Status.HELD, None)] * len(AiBudgetBucket.Scope.values)
                and buckets == {(scope, 1, 1) for scope in AiBudgetBucket.Scope.values},
                "UNKNOWN_PROVIDER_RESERVATIONS")
    else:
        for row, attempt in zip(rows, attempts, strict=True):
            expected_state = (AiDispatch.Status.RECONCILED if attempt["outcome"] == "content_error"
                              else AiDispatch.Status.SUCCEEDED)
            require(row["status"] == expected_state and row["usage_status"] == AiDispatch.UsageStatus.REPORTED
                    and row["model"] == attempt["model"] and row["accounted_amount"] == 0
                    and (row["input_tokens"], row["output_tokens"]) == (attempt["input_tokens"], attempt["output_tokens"]),
                    "SETTLED_PROVIDER_USAGE")
        require(holds == [(AiDispatchReservation.Status.SETTLED, 0)] * (len(slots) * len(AiBudgetBucket.Scope.values))
                and buckets == {(scope, 0, len(slots)) for scope in AiBudgetBucket.Scope.values},
                "SETTLED_PROVIDER_RESERVATIONS")
    evidence["governance"] = rows


def verify_analysis(args, analysis, guard):
    attempts = guard.snapshot()["attempts"]
    require(tuple(item["slot"] for item in attempts) == tuple(FRAMES)
            and all(item["usage_reconciled"] for item in attempts), "EXPECTED_SETTLED_VISION_SLOTS")
    if args.mode == "fake":
        expected = FRAME_SCENARIOS[args.fake_scenario]
        require(all(item["outcome"] == expected.get(item["slot"], "observations") for item in attempts),
                "FAKE_VISION_RESULT")
    groups = {name: [] for name in ("observations", "no_evidence", "content_error")}
    warnings = []
    for item in attempts:
        frame = {"id": item["slot"], "timestamp_ms": item["timestamp_ms"]}
        if item["outcome"] == "content_error":
            require(item["error_code"] == "INVALID_PROVIDER_RESPONSE", "FRAME_ERROR_CODE")
            frame["error_code"] = item["error_code"]
        require(item["outcome"] in groups, "TERMINAL_VISION_OUTCOME")
        groups[item["outcome"]].append(frame)
        if item["frame_warning"]:
            warnings.append({**frame, "error_code": item["frame_warning"]})
    if args.mode == "fake":
        require(bool(warnings) == (args.fake_scenario == "partial-f1"), "FRAME_WARNING_EXPECTATION")
    require(all(analysis["metadata"].get(name) == value for name, value in EXPECTED_MEDIA.items())
            and analysis["frames"] == groups["observations"]
            and analysis.get("no_evidence_frames", []) == groups["no_evidence"], "EXPECTED_FRAME_RESULT")
    partial = None
    if groups["content_error"] or groups["no_evidence"] or warnings:
        partial = {"expected_frames": len(FRAMES)}
        failures = groups["content_error"]
        if failures:
            partial["failed_frame"] = failures[0]
            if len(failures) > 1:
                partial["failed_frames"] = failures
        if warnings:
            partial["frame_warnings"] = warnings
    require(analysis.get("partial") == partial, "PARTIAL_FAILURE_PROVENANCE")


def verify_draft(proposal, approved_request):
    from apps.ai.video_quality import _completion_sources

    draft, = proposal["payload"]["tasks"]
    sources = _completion_sources(approved_request.data)
    summary, separator, criteria = draft["description"].partition("\n\nTiêu chí hoàn thành\n")
    lines = criteria.splitlines()
    require(summary and separator and lines
            and len(set(lines)) == len(lines) and set(lines) <= {f"- {source}" for source in sources.values()}
            and any(f"- {source}" in lines for ref, source in sources.items() if ref.startswith("O")),
            "COMPLETION_CRITERIA_PROVENANCE")


def exercise(args, run, guard, evidence, clock):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.test import override_settings
    from django.urls import reverse

    from apps.ai import governance, video_media
    from apps.ai.durable_services import _key_digest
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
        pace_dispatch(kwargs["policy"], last_attempt, clock)
        slot = kwargs["request"].frame_id
        try:
            return real_execute(**kwargs)
        finally:
            attempts = guard.snapshot()["attempts"]
            if attempts and attempts[-1]["slot"] == slot and attempts[-1]["outcome"] in (
                "observations", "no_evidence", "content_error",
            ):
                # Use Django's scoped idempotency identity to recover the
                # durable outcome. The guard checks the exact provider usage.
                dispatch = AiDispatch.objects.filter(
                    actor=kwargs["actor"], profile_id=kwargs["profile_id"], workspace_id=kwargs["workspace_id"],
                    key_digest=_key_digest(kwargs["idempotency_key"]), feature="video_analysis", execution_mode="GROQ_LIVE",
                ).values("id", "feature", "execution_mode", "status", "usage_status", "provider", "model",
                         "error_code", "billed_cost", "accounted_amount", "input_tokens", "output_tokens",
                         "input_token_limit", "output_token_limit").first()
                guard.record_accounted_frame(slot, dispatch)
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
        if response.status_code >= 400:
            code = getattr(response, "data", {}).get("code")
            if type(code) is str and re.fullmatch(r"[A-Z_]+", code):
                evidence["analysis_error_code"] = code
        terminal = HARD_FAILURES.get(args.fake_scenario) if args.mode == "fake" else None
        malformed = args.mode == "fake" and args.fake_scenario == "malformed"
        if terminal or malformed:
            http, error = terminal or (502, "INVALID_PROVIDER_RESPONSE")
            require(expect(response, http, "TERMINAL_ANALYSIS")["code"] == error, "TERMINAL_ANALYSIS_ERROR")
            if args.fake_scenario == "rate-limit":
                require(response.headers.get("Retry-After") == "61", "PROVIDER_RETRY_AFTER")
            analysis = expect(upload(), 200, "FAILED_UPLOAD_REPLAY")
            require(analysis["status"] == "FAILED" and analysis["error_code"] == error
                    and not analysis["frames"] and not analysis["observations"]
                    and not Task.objects.exists() and not AiProposal.objects.exists(), "FAILED_ANALYSIS_REPLAY")
            path = reverse("ai:video-analysis-propose", kwargs={**scope, "analysis_id": analysis["id"]})
            rejected = client.post(path, {"observations": [], "accept_partial": True}, format="json",
                                   HTTP_IDEMPOTENCY_KEY=str(uuid4()))
            expect(rejected, 409, "FAILED_ANALYSIS_SYNTHESIS")
            verify_accounting(guard, evidence, ("F1",) if terminal else tuple(FRAMES),
                              hard_error=error if terminal else None)
            evidence["analysis"] = analysis
            return "EXPECTED_STOP"

        analysis = expect(response, 201, "THREE_FRAME_ANALYSIS")
        evidence["analysis"] = analysis
        partial = analysis.get("partial")
        verify_analysis(args, analysis, guard)
        require(expect(upload(), 200, "UPLOAD_REPLAY") == analysis and guard.snapshot()["attempt_count"] == len(FRAMES),
                "UPLOAD_REPLAY_ADDED_DISPATCH")
        require(not Task.objects.exists() and not AiProposal.objects.exists(), "TASK_OR_DRAFT_BEFORE_SYNTHESIS")
        verify_accounting(guard, evidence, tuple(FRAMES))

        path = reverse("ai:video-analysis-propose", kwargs={**scope, "analysis_id": analysis["id"]})
        key = str(uuid4())
        if analysis["status"] == "NO_EVIDENCE":
            rejected = client.post(path, {"observations": [], "accept_partial": True,
                                   "requirements": PARTIAL_REQUIREMENTS, "task_count": 1}, format="json",
                                   HTTP_IDEMPOTENCY_KEY=key)
            capture_status(evidence, "no_evidence", rejected)
            expect(rejected, 400, "NO_EVIDENCE")
            require(guard.snapshot()["attempt_count"] == len(FRAMES)
                    and not Task.objects.exists() and not AiProposal.objects.exists(), "NO_EVIDENCE_SYNTHESIS")
            return "NO_EVIDENCE"
        require(analysis["status"] == ("PARTIAL" if partial else "SUCCEEDED"), "ANALYSIS_COVERAGE_STATUS")
        data, dropped = review_analysis(args, run, analysis, guard, evidence)
        if partial:
            without_consent = {name: value for name, value in data.items() if name != "accept_partial"}
            rejected = client.post(path, without_consent, format="json", HTTP_IDEMPOTENCY_KEY=key)
            capture_status(evidence, "no_consent", rejected)
            require(rejected.status_code == 400 and guard.snapshot()["attempt_count"] == len(FRAMES)
                    and not AiProposal.objects.exists(), "PARTIAL_CONSENT_REQUIRED")
        expected, _ = _synthesis_request(AiVideoAnalysis.objects.get(pk=analysis["id"]), data)
        if args.mode == "fake" and args.fake_scenario == "success":
            require(set(expected.data["frames"]) == {"F1", "F3"} and expected.data["approved"],
                    "UNSELECTED_FRAME_IN_SYNTHESIS")
        guard.authorize_synthesis(expected, dropped=dropped, accept_partial=bool(partial))
        refs = expected.schema["properties"]["tasks"]["items"]["properties"]["completion_refs"]["items"]["enum"]
        evidence["approved_synthesis"] = {
            "schema_name": expected.schema_name, "frames": expected.data["frames"], "completion_refs": refs,
            "digest": guard.snapshot()["synthesis_digest"], "accept_partial": bool(partial),
        }
        text_policy, _ = live_runtime()
        pace_dispatch(text_policy, last_attempt, clock)
        response = client.post(path, data, format="json", HTTP_IDEMPOTENCY_KEY=key)
        capture_status(evidence, "synthesis", response)
        proposal = expect(response, 201, "THREE_FRAME_SYNTHESIS")
        evidence["proposal"] = proposal
        verify_draft(proposal, expected)
        require(expect(client.post(path, data, format="json", HTTP_IDEMPOTENCY_KEY=key), 200, "SYNTHESIS_REPLAY")
                == proposal, "SYNTHESIS_REPLAY_DIFFERS")
        confirm(client, scope, proposal, guard, evidence)

    verify_accounting(guard, evidence, (*FRAMES, "text"))
    return "PARTIAL" if partial else "PASS"


def main():
    args = parse_args()
    scenario = args.fake_scenario if args.mode == "fake" else "live"
    evidence = {"window_kind": WINDOW_KIND, "run_id": args.run_id, "mode": args.mode, "scenario": scenario,
                "status": "STOPPED", "runtime_tpm": RUNTIME_TPM,
                "clock": "virtual" if args.mode == "fake" else "real"}
    run = guard = connections = transport = None
    try:
        run = verify_environment(args)
        sys.path.insert(0, str(ROOT / "backend"))
        clock = RehearsalClock() if args.mode == "fake" else None
        # Django model field defaults bind timezone.now at model import. The
        # fake clock must cover initialization as well as quota and settlement.
        quota_clock = patch("django.utils.timezone.now", clock.now) if clock else nullcontext()
        egress = rehearsal_egress(args.loopback_port) if clock else nullcontext()
        with egress, quota_clock:
            evidence["egress_isolated"] = bool(clock)
            import django

            django.setup()
            from django.db import connections as django_connections

            connections = django_connections
            evidence["database"] = verify_django(args)
            guard = MultiframeVideoGuard.create(run, run_id=args.run_id, mode=args.mode, deadline=DEADLINE,
                                               _clock=clock.guard_time if clock else None)
            if clock:
                transport = FakeTransport(scenario)
            key_patch = (patch("apps.ai.live_runtime._groq_api_key", return_value="synthetic-video-fake-only")
                         if transport else nullcontext())
            # The HTTP attempt throttle must see the same elapsed interval.
            # Keep its configured limit and enforcement active in rehearsal.
            throttle_clock = (patch("rest_framework.throttling.SimpleRateThrottle.timer", staticmethod(clock.epoch))
                              if clock else nullcontext())
            with throttle_clock, key_patch, guard.guarded_transport(fake_post=transport.post if transport else None):
                outcome = exercise(args, run, guard, evidence, clock)
            if transport:
                require(transport.count == guard.snapshot()["attempt_count"], "FAKE_SEND_COUNT")
            evidence["status"] = outcome
    except AcceptanceStop as error:
        evidence["error"] = str(error)
    except Exception as error:
        evidence["error"] = type(error).__name__
    finally:
        if guard is not None:
            guard.seal("finished" if evidence["status"] in ("PASS", "PARTIAL", "NO_EVIDENCE", "EXPECTED_STOP")
                       else "workflow_failed")
            evidence["guard"] = guard.snapshot()
            if "governance" not in evidence:
                try:
                    evidence["governance"] = dispatch_receipts()
                except Exception:
                    evidence["governance_receipt_unavailable"] = True
        evidence["fake_dispatch_count"] = transport.count if transport else 0
        evidence["real_provider_requests"] = evidence.get("guard", {}).get("attempt_count", 0) if scenario == "live" else 0
        if connections is not None:
            connections.close_all()
        if run:
            write_receipt(run / "result.json", redact_receipt(evidence, os.environ.get("GROQ_API_KEY")))
    print(json.dumps({name: evidence[name] for name in ("status", "error") if name in evidence}))
    success_states = ("PASS", "PARTIAL", "NO_EVIDENCE", "EXPECTED_STOP") if args.mode == "fake" else ("PASS", "PARTIAL")
    return 0 if evidence["status"] in success_states else 2


if __name__ == "__main__":
    sys.exit(main())
