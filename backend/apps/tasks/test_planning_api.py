from datetime import date, datetime, timedelta, timezone

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

from apps.audit.models import AuditLog
from apps.workspace.models import Profile, ProfileMembership, Workspace, WorkspaceMember
from apps.workspace.services import create_profile_with_owner

from .models import Task


class TaskPlanningApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        for name in ("owner", "manager", "editor", "viewer", "other", "staff"):
            setattr(cls, name, user_model.objects.create_user(
                username=f"planning-api-{name}", email=f"planning-api-{name}@example.test",
                password=None, is_staff=name == "staff",
            ))
        cls.profile = create_profile_with_owner(name="Planning API", owner=cls.owner)
        cls.workspace = Workspace.objects.create(
            profile=cls.profile, owner=cls.owner, name="October", period=date(2026, 10, 1),
        )
        cls.sibling = Workspace.objects.create(
            profile=cls.profile, owner=cls.owner, name="November", period=date(2026, 11, 1),
        )
        for user, role in ((cls.manager, "ADMIN"), (cls.editor, "MEMBER"), (cls.viewer, "VIEWER")):
            ProfileMembership.objects.create(profile=cls.profile, user=user, role="MEMBER")
            WorkspaceMember.objects.create(workspace=cls.workspace, user=user, role=role)
        cls.other_profile = create_profile_with_owner(name="Other planning tenant", owner=cls.other)
        cls.other_workspace = Workspace.objects.create(
            profile=cls.other_profile, owner=cls.other, name="Other October", period=date(2026, 10, 1),
        )
        cls.root = Task.objects.create(workspace=cls.workspace, created_by=cls.owner, title="Root")
        cls.child = Task.objects.create(
            workspace=cls.workspace, created_by=cls.owner, title="Child",
        )
        cls.grandchild = Task.objects.create(
            workspace=cls.workspace, created_by=cls.owner, title="Grandchild",
        )
        cls.sibling_task = Task.objects.create(workspace=cls.sibling, created_by=cls.owner, title="Sibling")
        cls.other_task = Task.objects.create(
            workspace=cls.other_workspace, created_by=cls.other, title="Other Task",
        )

    def setUp(self):
        self.client.force_login(self.owner)

    def url(self, name="task-list", task=None, **overrides):
        kwargs = {"profile_id": self.profile.id, "workspace_id": self.workspace.id, **overrides}
        if task is not None:
            kwargs["task_id"] = task.id if isinstance(task, Task) else task
        return reverse(f"tasks:{name}", kwargs=kwargs)

    def patch_task(self, task=None, payload=None):
        return self.client.patch(self.url("task-detail", task or self.child), payload or {}, format="json")

    def create(self, **payload):
        return self.client.post(self.url(), {"title": "New Task", **payload}, format="json")

    def test_removed_hierarchy_is_unavailable(self):
        self.assertEqual(self.create(parent_id=str(self.root.pk)).status_code, 400)
        self.assertEqual(self.patch_task(payload={"parent_id": None}).status_code, 400)
        detail = self.url("task-detail", self.root)
        self.assertNotIn("parent_id", self.client.get(detail).data)
        self.assertEqual(self.client.get(detail + "subtasks/").status_code, 404)

    def test_deadline_timezone_null_and_parent_deadline_are_independent(self):
        response = self.patch_task(payload={"deadline": "2026-10-29T17:00:00+07:00"})
        self.assertEqual(response.status_code, 200)
        self.child.refresh_from_db()
        self.root.refresh_from_db()
        self.assertEqual(self.child.deadline, datetime(2026, 10, 29, 10, tzinfo=timezone.utc))
        self.assertIsNone(self.root.deadline)
        self.assertEqual(self.child.status, "PENDING")
        naive = self.patch_task(payload={"deadline": "2026-10-30T09:00:00"})
        self.assertEqual(naive.status_code, 200)
        cleared = self.patch_task(payload={"deadline": None})
        self.assertEqual(cleared.status_code, 200)
        self.assertIsNone(cleared.data["deadline"])

    def test_invalid_and_overflowing_deadlines_are_400(self):
        for deadline in ("not-a-date", "2026-02-30T10:00:00Z", "10000-01-01T00:00:00Z", "0001-01-01T00:00:00+23:59", "9999-12-31T23:59:59-23:59"):
            with self.subTest(deadline=deadline):
                self.assertEqual(self.patch_task(payload={"deadline": deadline}).status_code, 400)
                self.assertEqual(self.client.get(self.url(), {"deadline_before": deadline}).status_code, 400)

    def test_invalid_priority_and_mass_assignment_do_not_mutate_task(self):
        for payload in ({"priority": "CRITICAL"}, {"parent_id": "bad-uuid"}, {"status": "COMPLETED"}, {"workspace_id": str(self.other_workspace.id)}):
            with self.subTest(payload=payload):
                self.assertEqual(self.patch_task(payload=payload).status_code, 400)
        self.child.refresh_from_db()
        self.assertEqual(self.child.priority, "MEDIUM")
        self.assertEqual(self.child.status, "PENDING")

    def test_status_priority_deadline_filtering_and_semantic_priority_order(self):
        base = datetime(2026, 10, 29, 12, tzinfo=timezone.utc)
        Task.objects.filter(pk=self.root.pk).update(priority="HIGH", deadline=base)
        Task.objects.filter(pk=self.child.pk).update(priority="LOW", deadline=base + timedelta(hours=1))
        Task.objects.filter(pk=self.grandchild.pk).update(priority="URGENT", status="ASSIGNED")
        ordered = self.client.get(self.url(), {"ordering": "priority"})
        self.assertEqual([row["priority"] for row in ordered.data["results"]], ["LOW", "HIGH", "URGENT"])
        reversed_order = self.client.get(self.url(), {"ordering": "-priority"})
        self.assertEqual([row["priority"] for row in reversed_order.data["results"]], ["URGENT", "HIGH", "LOW"])
        filtered = self.client.get(self.url(), {"priority": "URGENT", "status": "ASSIGNED"})
        self.assertEqual(filtered.data["count"], 1)
        bounded = self.client.get(self.url(), {"deadline_before": base.isoformat(), "deadline_after": base.isoformat()})
        self.assertEqual([str(row["id"]) for row in bounded.data["results"]], [str(self.root.id)])

    def test_deadline_sort_keeps_nulls_last_in_both_directions(self):
        base = datetime(2026, 10, 29, 12, tzinfo=timezone.utc)
        Task.objects.filter(pk=self.root.pk).update(deadline=base)
        Task.objects.filter(pk=self.child.pk).update(deadline=base + timedelta(hours=1))
        for ordering, expected in (("deadline", [self.root.id, self.child.id, self.grandchild.id]), ("-deadline", [self.child.id, self.root.id, self.grandchild.id])):
            result = self.client.get(self.url(), {"ordering": ordering})
            self.assertEqual([str(row["id"]) for row in result.data["results"]], [str(pk) for pk in expected])

    def test_invalid_filter_values_are_safe_and_consistent(self):
        for query in ({"priority": "INVALID"}, {"status": "INVALID"}, {"ordering": "title"}, {"parent_id": "bad"}, {"root_only": "true", "parent_id": str(self.root.id)}, {"deadline_after": "2026-10-30T00:00:00Z", "deadline_before": "2026-10-01T00:00:00Z"}):
            with self.subTest(query=query):
                self.assertEqual(self.client.get(self.url(), query).status_code, 400)

    def test_existing_pagination_and_format_query_semantics_are_preserved(self):
        last_page = self.client.get(self.url(), {"page_size": "1", "page": "last", "format": "json"})
        self.assertEqual(last_page.status_code, 200)
        self.assertEqual(len(last_page.data["results"]), 1)
        self.assertIsNone(last_page.data["next"])
        for page_size in ("invalid", "0", "-1"):
            with self.subTest(page_size=page_size):
                response = self.client.get(self.url(), {"page_size": page_size})
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.data["count"], 3)

    def test_priority_change_is_audited_without_implicit_status_change(self):
        response = self.patch_task(payload={"priority": "HIGH"})
        self.assertEqual(response.status_code, 200)
        audit = AuditLog.objects.filter(action="task.updated", entity_id=self.child.id).latest("created_at")
        self.assertIn("priority", audit.metadata["changed_fields"])
        self.assertEqual(response.data["status"], "PENDING")
