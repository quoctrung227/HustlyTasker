from datetime import date, datetime, timedelta, timezone
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from rest_framework.test import APITestCase

from apps.workspace.models import Profile, ProfileMembership, Workspace, WorkspaceMember
from apps.workspace.services import create_profile_with_owner

from .models import Task, TaskAssignment


NOW = datetime(2026, 12, 3, 10, tzinfo=timezone.utc)


class DashboardApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        for label in ("owner", "actor", "peer"):
            setattr(cls, label, get_user_model().objects.create_user(
                username=f"dashboard-{label}", email=f"dashboard-{label}@example.test",
            ))
        cls.profile = create_profile_with_owner(name="Team", owner=cls.owner)
        cls.membership = ProfileMembership.objects.create(profile=cls.profile, user=cls.actor)
        cls.management = create_profile_with_owner(name="Own organization", owner=cls.actor)
        cls.foreign = create_profile_with_owner(name="Unrelated organization", owner=cls.peer)
        for label, role, month in (("editor", "MEMBER", 1), ("manager", "ADMIN", 2), ("viewer", "VIEWER", 3), ("hidden", None, 4)):
            workspace = Workspace.objects.create(profile=cls.profile, owner=cls.owner, name=label, period=date(2026, month, 1))
            setattr(cls, label, workspace)
            if role:
                WorkspaceMember.objects.create(workspace=workspace, user=cls.actor, role=role)
        cls.own = Workspace.objects.create(profile=cls.management, owner=cls.actor, name="Own", period=date(2026, 1, 1))
        cls.other = Workspace.objects.create(profile=cls.foreign, owner=cls.peer, name="Foreign", period=date(2026, 1, 1))

    def setUp(self):
        self.client.force_authenticate(self.actor)
        self.url = reverse("dashboard")
        clock = patch("apps.tasks.dashboard.timezone.now", return_value=NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def make_task(self, workspace, title, *, status="ASSIGNED", hours=None, assigned=None):
        task = Task.objects.create(
            workspace=workspace, created_by=workspace.owner, title=title, status=status,
            deadline=NOW + timedelta(hours=hours) if hours is not None else None,
            description="Private description", script_url="https://example.test/private-script",
            estimated_compensation_vnd=1234567,
        )
        if assigned:
            TaskAssignment.objects.create(task=task, user=assigned)
        return task

    def summary(self, **query):
        response = self.client.get(self.url, query)
        self.assertEqual(response.status_code, 200, response.data)
        self.assertIn("no-store", response["Cache-Control"])
        return response.data

    def test_scope_applies_each_current_workspace_role_before_aggregating(self):
        mine = self.make_task(self.editor, "My current assignment", assigned=self.actor)
        self.make_task(self.editor, "Peer task", hours=1, status="WORKING", assigned=self.peer)
        self.make_task(self.editor, "Unassigned work", hours=1, status="PENDING")
        self.make_task(self.manager, "Managed due work", hours=1, status="WORKING")
        self.make_task(self.viewer, "Readable viewer work", hours=-1)
        self.make_task(self.own, "Owner working", status="WORKING")
        self.make_task(self.hidden, "Hidden workspace", hours=1, assigned=self.actor)
        self.make_task(self.other, "Hidden profile", hours=1, assigned=self.actor)
        TaskAssignment.objects.create(task=mine, user=self.peer, is_active=False)

        data = self.summary()
        self.assertEqual(data["counts"], {"to_start": 2, "working": 2, "due_soon": 1})
        self.assertEqual([row["title"] for row in data["attention"]], ["Readable viewer work", "Managed due work", "My current assignment"])
        self.assertEqual(set(data["attention"][2]), {"id", "title", "status", "deadline", "workspace_id", "workspace_name", "profile_id", "profile_name"})
        self.assertEqual({row["id"] for row in data["profiles"]}, {self.profile.id, self.management.id})
        self.assertNotIn("Peer task", repr(data))
        self.assertNotIn("Private description", repr(data))
        self.assertNotIn("1234567", repr(data))
        self.assertNotIn("private-script", repr(data))

    def test_rank_filters_bound_results_and_exclude_terminal_and_archived_work(self):
        self.make_task(self.own, "Overdue", hours=-1, status="WORKING")
        self.make_task(self.own, "Closest", hours=1, status="REVIEW")
        self.make_task(self.own, "Boundary", hours=72, status="WORKING")
        self.make_task(self.own, "Outside", hours=73, status="WORKING")
        self.make_task(self.own, "Assigned without deadline")
        self.make_task(self.own, "Already complete", hours=-3, status="COMPLETED")
        self.make_task(self.own, "Cancelled legacy", hours=-3, status="CANCELLED")
        self.make_task(self.manager, "Archived work", hours=-3)
        Workspace.objects.filter(pk=self.manager.pk).update(status=Workspace.Status.ARCHIVED)

        summary = self.summary()
        self.assertEqual([row["title"] for row in summary["attention"]], ["Overdue", "Closest", "Boundary"])
        self.assertEqual(summary["counts"], {"to_start": 1, "working": 3, "due_soon": 2})
        self.assertEqual([row["title"] for row in self.summary(attention="to_start")["attention"]], ["Assigned without deadline"])
        self.assertEqual([row["title"] for row in self.summary(attention="due_soon")["attention"]], ["Closest", "Boundary"])

    def test_recent_profile_order_is_ranked_only_inside_live_access(self):
        extra = create_profile_with_owner(name="Newer", owner=self.actor)
        newest = create_profile_with_owner(name="Newest", owner=self.actor)
        Profile.objects.filter(pk=extra.pk).update(created_at=self.management.created_at + timedelta(minutes=1))
        Profile.objects.filter(pk=newest.pk).update(created_at=self.management.created_at + timedelta(minutes=2))
        self.assertEqual([row["id"] for row in self.summary()["profiles"]], [self.profile.id, self.management.id, extra.id])
        recents = [self.foreign.id, newest.id, newest.id, self.profile.id]
        self.assertEqual([row["id"] for row in self.summary(recent=recents)["profiles"]], [newest.id, self.profile.id, self.management.id])
        ProfileMembership.objects.filter(pk=self.membership.pk).update(is_active=False)
        self.assertEqual([row["id"] for row in self.summary(recent=recents)["profiles"]], [newest.id, self.management.id, extra.id])

    def test_rollback_of_access_after_reassignment_and_effective_soft_deletion(self):
        transferred = self.make_task(self.editor, "Transferred", assigned=self.actor)
        assigned = self.make_task(self.editor, "Working child", status="WORKING", assigned=self.actor)
        root = self.make_task(self.editor, "Deleted parent", status="PENDING")
        Task.objects.filter(pk=assigned.pk).update(parent_id=root.pk)
        self.assertEqual(self.summary()["counts"]["working"], 1)
        TaskAssignment.objects.filter(task=transferred, is_active=True).update(is_active=False)
        TaskAssignment.objects.create(task=transferred, user=self.peer)
        Task.objects.filter(pk=root.pk).update(deleted_at=NOW, deleted_by=self.owner, purge_after=NOW + timedelta(days=30))
        self.assertEqual(self.summary()["counts"], {"to_start": 0, "working": 0, "due_soon": 0})
        Task.objects.filter(pk=root.pk).update(deleted_at=None, deleted_by=None, purge_after=None)
        self.assertEqual(self.summary()["counts"]["working"], 1)
        WorkspaceMember.objects.filter(workspace=self.editor, user=self.actor).update(is_active=False)
        self.assertEqual(self.summary()["counts"]["working"], 0)

    def test_query_count_stays_fixed_with_more_rows_and_input_is_strict(self):
        with CaptureQueriesContext(connection) as before:
            self.summary()
        for index in range(6):
            self.make_task(self.own, f"Additional task {index}", hours=index)
        with CaptureQueriesContext(connection) as after:
            result = self.summary()
        self.assertEqual(len(result["attention"]), 3)
        self.assertEqual(len(before), len(after))
        for query in ({"recent": "bad"}, {"recent": [self.profile.id] * 21}, {"attention": "unknown"}, {"user_id": self.peer.id}):
            self.assertEqual(self.client.get(self.url, query).status_code, 400)
        self.assertEqual(self.client.post(self.url, {}, format="json").status_code, 405)
        self.client.force_authenticate(user=None)
        self.assertEqual(self.client.get(self.url).status_code, 403)
