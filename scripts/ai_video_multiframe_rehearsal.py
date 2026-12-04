"""Fake-only, paced three-frame acceptance through the isolated Django workflow."""

import argparse
import base64
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
from http.client import HTTPSConnection
import io
import json
import os
from pathlib import Path
import re
import sys
import time
from unittest.mock import patch
from uuid import uuid4

from ai_video_acceptance_guard import (
    CLIP_SHA256,
    GROQ_ENDPOINT,
    MIN_SPACING_SECONDS,
    TEXT_MODEL,
    TEXT_RESERVE,
    VISION_MODEL,
    VISION_RESERVE,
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


ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / ".local_backups" / "HT-AI-MVP-VIDEO-MULTIFRAME"
FIXTURE = ROOT / ".local_backups" / "HT-AI-MVP-VIDEO-ROLLOUT" / "decoder" / "synthetic-video.mp4"
EMPTY_FIRST = ROOT / "backend/apps/ai/testdata/groq_video_empty_first_frame.json"
FRAMES = {
    "F1": (0, "91a9cc6866614acafce01b17e1b17ab0953071735f47e48c3222463abebac2e9",
           "MỞ ĐẦU, nền teal, vuông vàng bên phải."),
    "F2": (3000, "b3c399383fd6d0b11cea0b2d977ec41b82a7a747c63a87787e4f5866339d1538",
           "BA BƯỚC, nền xanh đậm, ba thanh san hô."),
    "F3": (4800, "0ad69fa8ff1f8cc489bae42204c1b01e7dbbfe26f56c6696d013b8d59f2f6d9b",
           "KẾT THÚC, nền nâu đỏ, khung vuông viền ngọc."),
}
SLOTS = (*FRAMES, "text")
RESERVATIONS = (VISION_RESERVE, VISION_RESERVE, VISION_RESERVE, TEXT_RESERVE)
WINDOW_KIND = "groq-video-quality-multiframe-fake-v2"
SCENARIOS = {
    "full": (set(), set()),
    "empty-first": ({"F1"}, set()),
    "empty-two": ({"F1", "F3"}, set()),
    "malformed-first": (set(), {"F1"}),
    "malformed-middle": (set(), {"F2"}),
    "malformed-last": (set(), {"F3"}),
    "malformed-all": (set(), set(FRAMES)),
    "empty-all": (set(FRAMES), set()),
}
TERMINAL_FAILURES = {
    "timeout": (504, "PROVIDER_TIMEOUT"),
    "rate-limited": (429, "RATE_LIMITED"),
    "invalid-usage": (502, "INVALID_PROVIDER_RESPONSE"),
}
REQUIREMENTS = "Dựng MP4 640×360 dài 6 giây, dùng cắt thẳng giữa ba mẫu tĩnh."
PARTIAL_REQUIREMENTS = "Dựng MP4 640×360 dài 6 giây. Giữ bố cục đã duyệt."
DRAFT = {
    "tasks": [{
        "title": "Dựng intro ba cảnh từ video mẫu",
        "description": (
            "Dựng MP4 640×360 dài 6 giây. F1 MỞ ĐẦU với hình vuông vàng trên nền teal. "
            "F2 BA BƯỚC với ba thanh san hô trên nền xanh đậm. "
            "F3 KẾT THÚC với khung vuông viền ngọc trên nền nâu đỏ. Cắt thẳng theo yêu cầu quản lý."
        ),
        "priority": "MEDIUM",
        "estimated_hours": None,
        "completion_refs": ["O1", "O2", "O3", "MANAGER"],
    }],
    "assumptions": [],
    "warnings": ["Cần xác minh chuyển động giữa các khung mẫu."],
}


def write_receipt(path, document):
    with path.open("x", encoding="utf-8", newline="\n") as output:
        from django.core.serializers.json import DjangoJSONEncoder

        json.dump(document, output, cls=DjangoJSONEncoder, ensure_ascii=False, indent=2)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())


class FakeWindow:
    """Provide fixture answers and keep a separate durable record of fake sends."""

    def __init__(self, run, scenario):
        self.run = run
        self.scenario = scenario
        self.terminal_failure = TERMINAL_FAILURES.get(scenario)
        self.empty_frames, self.failed_frames = SCENARIOS.get(scenario, (set(), set()))
        self.valid_frames = {ref: fixture for ref, fixture in FRAMES.items()
                             if ref not in self.empty_frames and ref not in self.failed_frames}
        self.slots = ("F1",) if self.terminal_failure else SLOTS if self.valid_frames else tuple(FRAMES)
        self.requirements = REQUIREMENTS if scenario == "full" else PARTIAL_REQUIREMENTS
        self.attempts = []
        self.last_send = None
        self.policy = None

    def pace(self, policy):
        from django.utils import timezone

        from apps.ai.governance import _groq_capacity

        if self.last_send is not None:
            time.sleep(max(0, self.last_send + MIN_SPACING_SECONDS - time.monotonic()))
        require(_groq_capacity(policy, timezone.now()) == 1, "EXPECTED_SINGLE_ROLLING_SLOT")
        self.policy = policy

    def check_reservation(self, model, tokens):
        from django.utils import timezone

        from apps.ai.governance import _groq_capacity
        from apps.ai.models import AiBudgetBucket, AiDispatch, AiDispatchReservation

        dispatch = AiDispatch.objects.get(status=AiDispatch.Status.DISPATCHING)
        holds = set(dispatch.reservations.values_list("bucket__scope", "status"))
        require(dispatch.model == model and dispatch.input_token_limit + dispatch.output_token_limit == tokens
                and holds == {(scope, AiDispatchReservation.Status.HELD) for scope in AiBudgetBucket.Scope.values}
                and _groq_capacity(self.policy, timezone.now()) == 0, "RESERVATION_BEFORE_FAKE_SEND")

    def post(self, _transport, *, url, body, **_kwargs):
        from apps.ai.groq_adapter import GroqTransportResponse

        require(url == GROQ_ENDPOINT and len(self.attempts) < len(self.slots), "FAKE_EGRESS_LIMIT")
        index = len(self.attempts)
        slot = self.slots[index]
        wire = json.loads(body)
        self.check_reservation(wire["model"], RESERVATIONS[index])
        schema = wire["response_format"]["json_schema"]
        require(schema["strict"] is True and wire["stream"] is False, "STRICT_PROVIDER_SCHEMA")
        user = wire["messages"][-1]["content"]
        require(wire["messages"][-1]["role"] == "user", "PROVIDER_INPUT_ROLE")
        if slot in FRAMES:
            timestamp, frame_hash, description = FRAMES[slot]
            require(wire["model"] == VISION_MODEL and wire["max_completion_tokens"] == 512
                    and schema["name"] == "hustlytasker_video_frame_v1" and len(user) == 2
                    and user[0]["type"] == "text" and user[1]["type"] == "image_url", "VISION_WIRE")
            frame = json.loads(user[0]["text"])
            image = user[1]["image_url"]["url"]
            require(frame["frame_id"] == slot and frame["timestamp_ms"] == timestamp
                    and image.startswith("data:image/jpeg;base64,"), "FRAME_PROVENANCE")
            require(sha256(base64.b64decode(image.split(",", 1)[1], validate=True)).hexdigest() == frame_hash,
                    "FRAME_HASH")
            content = {"frame_id": slot, "timestamp_ms": timestamp, "observations": [
                {"category": "GRAPHICS", "certainty": "OBSERVED", "description": description},
            ]}
            tokens = (908, 303)
            if slot in self.empty_frames:
                content = json.loads(EMPTY_FIRST.read_text(encoding="utf-8")) if slot == "F1" else {
                    "frame_id": slot, "timestamp_ms": timestamp, "observations": [],
                }
                tokens = (886, 21)
            elif slot in self.failed_frames:
                content = '{"observations":[}'
            elif self.scenario == "empty-first" and slot == "F2":
                content["observations"].append({"category": "VERIFY", "certainty": "UNKNOWN", "description": ""})
        else:
            require(wire["model"] == TEXT_MODEL and wire["max_completion_tokens"] == 1024
                    and schema["name"] == "hustlytasker_video_task_plan_v2", "SYNTHESIS_WIRE")
            observation_refs = [f"O{position}" for position in range(1, len(self.valid_frames) + 1)]
            choices = schema["schema"]["properties"]["tasks"]["items"]["properties"]["completion_refs"]["items"]["enum"]
            require(choices == [*observation_refs, "MANAGER", "MEDIA"], "SYNTHESIS_REFERENCE_ENUM")
            self.check_synthesis(json.loads(user))
            content = DRAFT
            if self.scenario != "full":
                content = {**DRAFT, "tasks": [{**DRAFT["tasks"][0],
                    "title": "Dựng intro từ bố cục đã duyệt",
                    "description": "Dựng MP4 640×360 dài 6 giây, tham khảo bố cục " + " và ".join(self.valid_frames) + ".",
                    "completion_refs": [*observation_refs, "MANAGER", "MEDIA"],
                }]}
            tokens = (726, 220)
        now = time.monotonic()
        require(self.last_send is None or now - self.last_send >= MIN_SPACING_SECONDS, "FAKE_DISPATCH_NOT_PACED")
        receipt = {
            "slot": slot, "model": wire["model"], "reserved_tokens": RESERVATIONS[index],
            "at_monotonic": now, "provider_transport": "fake", "strict": True,
            "input_tokens": tokens[0], "output_tokens": tokens[1], "schema_name": schema["name"],
        }
        if self.terminal_failure:
            receipt.update(input_tokens=None, output_tokens=None, fake_failure=self.scenario)
        write_receipt(self.run / f"attempt-{index + 1}.json", receipt)
        self.attempts.append(receipt)
        self.last_send = now
        if self.scenario == "timeout":
            raise TimeoutError()
        if self.scenario == "rate-limited":
            return GroqTransportResponse(429, b"", "61")
        envelope = {
            "object": "chat.completion", "model": wire["model"],
            "choices": [{"index": 0, "finish_reason": "stop", "message": {
                "role": "assistant", "content": content if isinstance(content, str) else json.dumps(content, ensure_ascii=False),
            }}],
            "usage": {"prompt_tokens": tokens[0], "completion_tokens": tokens[1], "total_tokens": sum(tokens)},
        }
        if self.scenario == "invalid-usage":
            envelope["usage"]["total_tokens"] += 1
        return GroqTransportResponse(200, json.dumps(envelope, ensure_ascii=False).encode())

    def check_synthesis(self, data):
        require(set(data) == {"frames", "media", "observations", "approved", "requirements", "count", "deadline"}
                and self.valid_frames and data["frames"] == {ref: fixture[0] for ref, fixture in self.valid_frames.items()}
                and data["media"] == EXPECTED_MEDIA and data["approved"] == []
                and data["requirements"] == self.requirements and data["count"] == 1
                and data["deadline"] == DEADLINE, "SYNTHESIS_INPUT_PROVENANCE")
        expected = [["GRAPHICS", "OBSERVED", ref, fixture[2]] for ref, fixture in self.valid_frames.items()]
        require(data["observations"] == expected, "VALIDATED_OBSERVATIONS_REQUIRED")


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
            and not any(name in os.environ for name in ("GROQ_API_KEY", "OPENAI_API_KEY", "PGSERVICE")),
            "KEYLESS_PROCESS_REQUIRED")
    run = STAGE / f"fake-{args.run_id}"
    require(run.is_dir() and run.resolve() == run and not any(run.iterdir()), "FRESH_REHEARSAL_RECEIPT")
    require(FIXTURE.is_file() and sha256(FIXTURE.read_bytes()).hexdigest() == CLIP_SHA256, "SYNTHETIC_CLIP_HASH")
    return run


def bootstrap(args):
    from django.conf import settings
    from django.core.management import call_command
    from django.db import connection
    from django.db.migrations.executor import MigrationExecutor

    config = connection.settings_dict
    require((config["NAME"], config["HOST"], int(config["PORT"]), config["USER"])
            == (args.database, "127.0.0.1", args.loopback_port, "ht_video_acceptance")
            and not any((settings.AI_LIVE_ENABLED, settings.AI_VIDEO_ENABLED, settings.AI_FIXTURE_ENABLED,
                         settings.TRASH_PURGE_ENABLED))
            and settings.MAILERS["default"]["BACKEND"] == "django.core.mail.backends.locmem.EmailBackend",
            "ISOLATED_BOOTSTRAP_SETTINGS")
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), system_identifier::text, current_setting('server_version_num'), "
                       "(SELECT count(*) FROM pg_tables WHERE schemaname = 'public') FROM pg_control_system()")
        require(cursor.fetchone() == (args.database, args.system_id, "160014", 0), "ISOLATED_DATABASE_NOT_EMPTY")
    executor = MigrationExecutor(connection)
    plan = executor.migration_plan(executor.loader.graph.leaf_nodes())
    require(len(plan) == 48 and not any(backwards for _, backwards in plan)
            and any((migration.app_label, migration.name) == ("ai", "0005_video_analysis")
                    for migration, _ in plan), "ISOLATED_MIGRATION_GRAPH")
    with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
        call_command("migrate", interactive=False, verbosity=0)
        call_command("check", fail_level="WARNING", verbosity=0)
    executor = MigrationExecutor(connection)
    require(not executor.migration_plan(executor.loader.graph.leaf_nodes())
            and len(executor.loader.applied_migrations) == 48, "ISOLATED_MIGRATION_STATE")
    connection.close()
    return {"status": "PASS", "database": args.database, "system_id": args.system_id, "migrations": 48}


def exercise(window, evidence):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.test import override_settings
    from django.urls import reverse

    from apps.ai import governance, video_media
    from apps.ai.live_runtime import OpenAIHttpsTransport, live_runtime
    from apps.ai.groq_adapter import GroqHttpsTransport
    from apps.ai.models import AiProposal, AiVideoAnalysis
    from apps.tasks.models import Task, TaskAssignment

    real_prepare = video_media.prepare_video
    real_execute = governance.execute_video_frame

    def prepare(upload, *, max_frames):
        require(max_frames == 1, "EXPECTED_SINGLE_FRAME_BUDGET_PER_WINDOW")
        evidence["normal_upload_capacity"] = max_frames
        evidence["rehearsal_samples"] = len(FRAMES)
        return real_prepare(upload, max_frames=len(FRAMES))

    def execute(**kwargs):
        window.pace(kwargs["policy"])
        return real_execute(**kwargs)

    def deny_openai(*_args, **_kwargs):
        raise AcceptanceStop("OPENAI_EGRESS_REFUSED")

    def deny_https(*_args, **_kwargs):
        raise AcceptanceStop("UNEXPECTED_HTTPS_EGRESS")

    email, password, scope = seed_fixture()
    client = client_for_actor(email, password)
    upload_path = reverse("ai:video-analysis-list", kwargs=scope)
    upload_key = str(uuid4())

    def upload():
        return client.post(upload_path, {
            "video": SimpleUploadedFile("synthetic-video.mp4", FIXTURE.read_bytes(), content_type="video/mp4"),
            "share_consent": "true",
        }, format="multipart", HTTP_IDEMPOTENCY_KEY=upload_key)

    with (override_settings(AI_VIDEO_MAX_FRAMES=3),
          patch("apps.ai.live_runtime._groq_api_key", return_value="synthetic-video-fake-only"),
          patch.object(GroqHttpsTransport, "post", lambda transport, **kwargs: window.post(transport, **kwargs)),
          patch.object(OpenAIHttpsTransport, "post", deny_openai),
          patch.object(HTTPSConnection, "connect", deny_https),
          patch.object(video_media, "prepare_video", prepare),
          patch.object(governance, "execute_video_frame", execute)):
        response = upload()
        capture_status(evidence, "analysis", response)
        if window.terminal_failure or len(window.failed_frames) == len(FRAMES):
            expected_http, expected_error = window.terminal_failure or (502, "INVALID_PROVIDER_RESPONSE")
            require(expect(response, expected_http, "TERMINAL_ANALYSIS")["code"] == expected_error,
                    "TERMINAL_ANALYSIS_ERROR")
            if window.scenario == "rate-limited":
                require(response.headers.get("Retry-After") == "61", "PROVIDER_RETRY_AFTER")
            failed = expect(upload(), 200, "FAILED_UPLOAD_REPLAY")
            require(failed["status"] == "FAILED" and failed["error_code"] == expected_error
                    and not failed["frames"] and not failed["observations"], "FAILED_RECEIPT_REPLAY")
            require(AiVideoAnalysis.objects.count() == 1 and not Task.objects.exists()
                    and not AiProposal.objects.exists(), "FAILED_ANALYSIS_CREATED_BUSINESS_DATA")
            synthesis_path = reverse("ai:video-analysis-propose", kwargs={**scope, "analysis_id": failed["id"]})
            expect(client.post(synthesis_path, {"observations": [], "accept_partial": True}, format="json",
                               HTTP_IDEMPOTENCY_KEY=str(uuid4())), 409, "FAILED_ANALYSIS_SYNTHESIS")
            if window.terminal_failure:
                check_unknown_dispatch(window, evidence, expected_error)
            else:
                check_dispatches(window, evidence, tuple(FRAMES))
            evidence["analysis"] = failed
            return
        analysis = expect(response, 201, "THREE_FRAME_ANALYSIS")
        empty_frames = window.empty_frames
        failed_frames = window.failed_frames
        partial = bool(empty_frames or failed_frames)
        expected_status = "SUCCEEDED" if not partial else "PARTIAL" if window.valid_frames else "NO_EVIDENCE"
        expected_partial = {"expected_frames": len(FRAMES)} if partial else None
        if failed_frames:
            failed = [{"id": ref, "timestamp_ms": frame[0], "error_code": "INVALID_PROVIDER_RESPONSE"}
                      for ref, frame in FRAMES.items() if ref in failed_frames]
            expected_partial["failed_frame"] = failed[0]
            if len(failed) > 1:
                expected_partial["failed_frames"] = failed
        if window.scenario == "empty-first":
            expected_partial["frame_warnings"] = [{"id": "F2", "timestamp_ms": FRAMES["F2"][0],
                                                   "error_code": "INVALID_OBSERVATION_DESCRIPTION"}]
        require(analysis["status"] == expected_status
                and all(analysis["metadata"].get(name) == val for name, val in EXPECTED_MEDIA.items())
                and analysis["frames"] == [{"id": ref, "timestamp_ms": fixture[0]}
                                           for ref, fixture in window.valid_frames.items()]
                and analysis.get("no_evidence_frames", []) == [{"id": ref, "timestamp_ms": fixture[0]}
                    for ref, fixture in FRAMES.items() if ref in empty_frames]
                and analysis.get("partial") == expected_partial,
                "EXACT_THREE_FRAME_RESULT")
        for ref, fixture in FRAMES.items():
            require(any(item["frame_ids"] == [ref] and item["certainty"] == "OBSERVED"
                        and item["description"] == fixture[2] for item in analysis["observations"])
                    == (ref in window.valid_frames),
                    "SCENE_FIXTURE_NOT_RETURNED")
        require(expect(upload(), 200, "UPLOAD_REPLAY") == analysis and len(window.attempts) == 3,
                "UPLOAD_REPLAY_ADDED_DISPATCH")
        evidence["analysis"] = analysis
        require(not Task.objects.exists() and not AiProposal.objects.exists(), "TASK_OR_DRAFT_BEFORE_SYNTHESIS")

        synthesis_path = reverse("ai:video-analysis-propose", kwargs={**scope, "analysis_id": analysis["id"]})
        synthesis_key = str(uuid4())
        synthesis_data = {"observations": analysis["observations"], "requirements": window.requirements,
                          "task_count": 1, "target_deadline": DEADLINE}
        if partial:
            rejected = client.post(synthesis_path, synthesis_data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key)
            capture_status(evidence, "without_consent", rejected)
            expect(rejected, 400, "PARTIAL_CONSENT")
            require(len(window.attempts) == len(FRAMES) and not AiProposal.objects.exists(),
                    "SYNTHESIS_ATTEMPT_BEFORE_CONSENT")
            synthesis_data["accept_partial"] = True
        if expected_status == "NO_EVIDENCE":
            rejected = client.post(synthesis_path, synthesis_data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key)
            capture_status(evidence, "no_evidence", rejected)
            expect(rejected, 400, "NO_EVIDENCE")
            require(not Task.objects.exists() and not AiProposal.objects.exists(), "NO_EVIDENCE_CREATED_DRAFT")
            check_dispatches(window, evidence, tuple(FRAMES))
            return

        text_policy, _ = live_runtime()
        window.pace(text_policy)
        response = client.post(synthesis_path, synthesis_data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key)
        capture_status(evidence, "synthesis", response)
        proposal = expect(response, 201, "THREE_FRAME_SYNTHESIS")
        evidence["proposal"] = proposal
        draft, = proposal["payload"]["tasks"]
        require(draft["estimated_hours"] is None and draft["parent_ref"] is None and not Task.objects.exists(),
                "DRAFT_EDITS_OR_UNEXPECTED_TASK")
        require("Tiêu chí hoàn thành" in draft["description"]
                and all((f"quan sát {ref} «{fixture[2]}»" in draft["description"]) == (ref in window.valid_frames)
                        for ref, fixture in FRAMES.items()), "COMPLETION_CRITERIA_PROVENANCE")
        require(expect(client.post(synthesis_path, synthesis_data, format="json", HTTP_IDEMPOTENCY_KEY=synthesis_key),
                       200, "SYNTHESIS_REPLAY") == proposal, "SYNTHESIS_REPLAY_DIFFERS")

        payload = {**proposal["payload"], "tasks": [{**draft, "estimated_hours": "3.25"}]}
        confirm = reverse("ai:proposal-confirm", kwargs={**scope, "proposal_id": proposal["proposal_id"]})
        confirmation = {"proposal_revision": proposal["revision"], "confirmed": True, "payload": payload}
        key = str(uuid4())
        response = client.post(confirm, confirmation, format="json", HTTP_IDEMPOTENCY_KEY=key)
        capture_status(evidence, "confirm", response)
        expect(response, 201, "CONFIRM")
        expect(client.post(confirm, confirmation, format="json", HTTP_IDEMPOTENCY_KEY=key), 200, "CONFIRM_REPLAY")
        task = Task.objects.get()
        detail = reverse("tasks:task-detail", kwargs={**scope, "task_id": task.pk})
        require(task.parent_id is None and task.estimated_hours == Decimal("3.25")
                and task.deadline == datetime.fromisoformat(DEADLINE) and not TaskAssignment.objects.exists()
                and task.description == draft["description"]
                and expect(client.get(detail), 200, "TASK_READBACK")["estimated_hours"] == "3.25",
                "TASK_CONFIRMATION_PERSISTENCE")
        evidence["confirmed_task"] = {"estimated_hours": "3.25", "assignment_count": 0, "task_count": 1,
                                     "deadline": DEADLINE, "idempotent_replay": True}

    check_dispatches(window, evidence, SLOTS)


def check_dispatches(window, evidence, slots):
    from apps.ai.models import AiBudgetBucket, AiDispatch, AiDispatchReservation

    rows = dispatch_receipts()
    require(tuple(item["slot"] for item in window.attempts) == slots and len(rows) == len(slots)
            and all(item["status"] == (AiDispatch.Status.RECONCILED if fake["slot"] in window.failed_frames
                                       else AiDispatch.Status.SUCCEEDED)
                    and item["usage_status"] == AiDispatch.UsageStatus.REPORTED and item["billed_cost"] is None
                    and item["model"] == fake["model"] and item["input_tokens"] == fake["input_tokens"]
                    and item["output_tokens"] == fake["output_tokens"]
                    and item["input_token_limit"] + item["output_token_limit"] == fake["reserved_tokens"]
                    for item, fake in zip(rows, window.attempts, strict=True)),
            "DISPATCH_ACCOUNTING")
    holds = list(AiDispatchReservation.objects.values_list("status", "settled_amount"))
    buckets = set(AiBudgetBucket.objects.values_list("scope", "active_count", "request_count"))
    require(len(holds) == len(slots) * len(AiBudgetBucket.Scope.values)
            and all(status == AiDispatchReservation.Status.SETTLED and amount == 0 for status, amount in holds)
            and buckets == {(scope, 0, len(slots)) for scope in AiBudgetBucket.Scope.values}, "SETTLEMENT_SCOPES")
    evidence["governance"] = rows
    evidence["settled_scope_reservations"] = len(holds)


def check_unknown_dispatch(window, evidence, error):
    from apps.ai.models import AiBudgetBucket, AiDispatch, AiDispatchReservation

    require([item["slot"] for item in window.attempts] == ["F1"] and AiDispatch.objects.count() == 1,
            "TERMINAL_FAILURE_SENT_MORE_THAN_ONCE")
    row = AiDispatch.objects.get()
    require(row.status == AiDispatch.Status.OUTCOME_UNKNOWN and row.error_code == error
            and row.usage_status == AiDispatch.UsageStatus.UNKNOWN and row.input_tokens is None
            and row.output_tokens is None and row.billed_cost is None
            and row.input_token_limit + row.output_token_limit == VISION_RESERVE, "UNKNOWN_PROVIDER_USAGE")
    holds = set(row.reservations.values_list("bucket__scope", "status", "settled_amount"))
    require(holds == {(scope, AiDispatchReservation.Status.HELD, None) for scope in AiBudgetBucket.Scope.values}
            and set(AiBudgetBucket.objects.values_list("scope", "active_count", "request_count"))
            == {(scope, 1, 1) for scope in AiBudgetBucket.Scope.values}, "UNKNOWN_PROVIDER_RESERVATIONS")
    evidence["governance"] = dispatch_receipts()
    evidence["retained_scope_reservations"] = len(holds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--database", required=True)
    parser.add_argument("--system-id", required=True)
    parser.add_argument("--loopback-port", required=True, type=int)
    parser.add_argument("--scenario", choices=(*SCENARIOS, *TERMINAL_FAILURES), default="full")
    parser.add_argument("--bootstrap", action="store_true")
    args = parser.parse_args()
    run = None
    window = None
    evidence = {"window_kind": WINDOW_KIND, "status": "STOPPED", "provider_requests": 0,
                "runtime_tpm": 6000, "scenario": args.scenario}
    try:
        run = verify_environment(args)
        sys.path.insert(0, str(ROOT / "backend"))
        import django

        django.setup()
        if args.bootstrap:
            print(json.dumps(bootstrap(args)))
            return 0
        from django.db import connections

        args.mode = "fake"
        evidence["database"] = verify_django(args)
        window = FakeWindow(run, args.scenario)
        try:
            exercise(window, evidence)
        finally:
            connections.close_all()
        evidence["status"] = "PASS"
    except AcceptanceStop as error:
        evidence["error"] = str(error)
    except Exception as error:
        evidence["error"] = type(error).__name__
    finally:
        if window:
            evidence["attempts"] = window.attempts
            evidence["reserved_tokens"] = sum(item["reserved_tokens"] for item in window.attempts)
        if run and not args.bootstrap:
            write_receipt(run / "result.json", evidence)
    print(json.dumps({name: evidence[name] for name in ("status", "error") if name in evidence}))
    return 0 if evidence["status"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
