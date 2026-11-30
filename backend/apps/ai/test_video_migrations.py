"""Owned PostgreSQL migration, legacy preservation and catalog checks for AI 0005."""

from datetime import timedelta

from django.db import IntegrityError, connection, transaction
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase
from django.utils import timezone

from apps.audit.models import AuditLog
from apps.tasks.services import create_task

from .test_governance import GovernanceData
from .video_vision import VISION_MODEL


OLD = ("ai", "0004_groq_governance")
NEW = ("ai", "0005_video_analysis")
TABLE = "ai_aivideoanalysis"


class AIVideoMigrationTests(GovernanceData, TransactionTestCase):
    def setUp(self):
        self.addCleanup(self.restore_latest)
        self.old = self.migrate(OLD)
        self.data()

    def migrate(self, target):
        executor = MigrationExecutor(connection)
        executor.migrate([target])
        return executor.loader.project_state([target]).apps

    def restore_latest(self):
        executor = MigrationExecutor(connection)
        executor.migrate(executor.loader.graph.leaf_nodes())

    def scoped_fields(self):
        return {"actor_id": self.owner.pk, "profile_id": self.profile.pk, "workspace_id": self.workspace.pk}

    def dispatch_fields(self, **changes):
        now = timezone.now()
        return {
            **self.scoped_fields(), "feature": "task_plan", "provider": "groq", "model": "openai/gpt-oss-120b",
            "execution_mode": "GROQ_LIVE", "config_version": "synthetic-v1", "pricing_version": "synthetic-v1",
            "key_digest": "a" * 64, "body_digest": "b" * 64, "policy_digest": "e" * 64,
            "reserved_amount": 0, "input_token_limit": 4096, "output_token_limit": 512,
            "created_at": now, "lease_expires_at": now + timedelta(minutes=5),
        } | changes

    def test_forward_and_empty_reverse_preserve_prior_rows_and_catalog(self):
        created_task = create_task(**self.scope(), title="Tác vụ mẫu giữ qua migration")
        actor, profile, workspace = (self.owner, self.profile, self.workspace)
        Proposal = self.old.get_model("ai", "AiProposal")
        Dispatch = self.old.get_model("ai", "AiDispatch")
        Bucket = self.old.get_model("ai", "AiBudgetBucket")
        Reservation = self.old.get_model("ai", "AiDispatchReservation")
        now = timezone.now()
        proposal = Proposal.objects.create(**self.scoped_fields(), scenario_id="groq-live-v1",
                                           payload={"synthetic": True}, created_at=now,
                                           expires_at=now + timedelta(minutes=30),
                                           payload_expires_at=now + timedelta(days=7))
        groq = Dispatch.objects.create(**self.dispatch_fields(proposal_id=proposal.pk))
        Dispatch.objects.create(**self.dispatch_fields(key_digest="f" * 64, model="gpt-5.4-mini",
                                                       provider="openai", execution_mode="OPENAI_LIVE"))
        bucket = Bucket.objects.create(scope="GLOBAL", execution_mode="GROQ_LIVE", policy_version="synthetic-v1",
                                       request_limit=4, concurrency_limit=1, request_count=1, active_count=1)
        Reservation.objects.create(dispatch_id=groq.pk, bucket_id=bucket.pk, amount=0)

        def snapshot(apps):
            return {name: list(apps.get_model("ai", name).objects.order_by("pk").values())
                    for name in ("AiProposal", "AiDispatch", "AiBudgetBucket", "AiDispatchReservation")}

        before = snapshot(self.old)
        audit_before = list(AuditLog.objects.order_by("pk").values())
        with connection.cursor() as cursor:
            dispatch_columns = connection.introspection.get_table_description(cursor, "ai_aidispatch")
        self.assertNotIn(TABLE, connection.introspection.table_names())

        new = self.migrate(NEW)
        self.assertEqual(snapshot(new), before)
        self.assertFalse(new.get_model("ai", "AiVideoAnalysis").objects.exists())
        self.assertEqual(list(AuditLog.objects.order_by("pk").values()), audit_before)
        self.assertTrue(type(created_task).objects.filter(pk=created_task.pk, workspace=workspace).exists())
        with connection.cursor() as cursor:
            self.assertEqual(connection.introspection.get_table_description(cursor, "ai_aidispatch"), dispatch_columns)
            constraints = connection.introspection.get_constraints(cursor, TABLE)
            self.assertTrue({"ai_vid_lifecycle", "ai_vid_scope_key_unique", "ai_vid_synthesis_claim",
                             "ai_vid_result_expiry_idx"}.issubset(constraints))
            cursor.execute("SELECT bool_and(convalidated) FROM pg_constraint WHERE conrelid = %s::regclass", [TABLE])
            self.assertIs(cursor.fetchone()[0], True)
            cursor.execute("SELECT bool_and(indisvalid AND indisready) FROM pg_index WHERE indrelid = %s::regclass", [TABLE])
            self.assertIs(cursor.fetchone()[0], True)
        reverted = self.migrate(OLD)
        self.assertNotIn(TABLE, connection.introspection.table_names())
        self.assertEqual(snapshot(reverted), before)
        self.assertTrue(type(profile).objects.filter(pk=profile.pk).exists())
        self.assertTrue(type(actor).objects.filter(pk=actor.pk).exists())

    def test_vision_origin_and_early_scrubbing_constraints(self):
        state = self.migrate(NEW)
        Dispatch = state.get_model("ai", "AiDispatch")
        Analysis = state.get_model("ai", "AiVideoAnalysis")
        good = self.dispatch_fields(feature="video_analysis", model=VISION_MODEL)
        for invalid in ({"model": "openai/gpt-oss-120b"}, {"provider": "openai", "execution_mode": "OPENAI_LIVE"}):
            with self.subTest(invalid=invalid), self.assertRaises(IntegrityError), transaction.atomic():
                Dispatch.objects.create(**(good | invalid))
        Dispatch.objects.create(**good)
        now = timezone.now()
        base = {**self.scoped_fields(), "key_digest": "a" * 64, "upload_digest": "b" * 64,
                "created_at": now, "expires_at": now + timedelta(hours=24)}
        row = Analysis.objects.create(**base)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Analysis.objects.create(**base)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Analysis.objects.filter(pk=row.pk).update(status="SUCCEEDED", scrubbed_at=now)
        Analysis.objects.filter(pk=row.pk).update(status="SUCCEEDED", result={"observations": []})
        self.assertEqual(Analysis.objects.get(pk=row.pk).result, {"observations": []})
