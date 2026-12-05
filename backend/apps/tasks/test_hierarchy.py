"""Task planning service invariants retained after hierarchy removal."""
from datetime import date, datetime, timedelta, timezone as datetime_timezone

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.audit.models import AuditLog
from apps.workspace.access import TenantAccessNotFound
from apps.workspace.models import Profile, ProfileMembership, Workspace, WorkspaceMember
from apps.workspace.services import create_profile_with_owner

from .models import Task
from .services import create_task, update_task


User = get_user_model()


class TaskHierarchyServiceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        def user(suffix):
            return User.objects.create_user(
                email=f"hierarchy-{suffix}@example.test",
                username=f"hierarchy-{suffix}",
                password=None,
            )

        cls.owner = user("owner")
        cls.profile_admin = user("profile-admin")
        cls.workspace_admin = user("workspace-admin")
        cls.editor = user("editor")
        cls.viewer = user("viewer")
        cls.staff = user("staff")
        cls.other_owner = user("other-owner")
        cls.profile = create_profile_with_owner(name="Hierarchy Profile", owner=cls.owner)
        cls.workspace = Workspace.objects.create(
            profile=cls.profile, owner=cls.owner, name="Hierarchy October",
            period=date(2026, 10, 1),
        )
        cls.other_workspace = Workspace.objects.create(
            profile=cls.profile, owner=cls.owner, name="Hierarchy November",
            period=date(2026, 11, 1),
        )
        for actor, profile_role, workspace_role in (
            (cls.profile_admin, ProfileMembership.Role.ADMIN, None),
            (cls.workspace_admin, ProfileMembership.Role.MEMBER, WorkspaceMember.Role.ADMIN),
            (cls.editor, ProfileMembership.Role.MEMBER, WorkspaceMember.Role.MEMBER),
            (cls.viewer, ProfileMembership.Role.MEMBER, WorkspaceMember.Role.VIEWER),
        ):
            membership = ProfileMembership.objects.create(
                profile=cls.profile, user=actor, role=profile_role,
            )
            if actor == cls.editor:
                cls.editor_membership = membership
            if workspace_role:
                WorkspaceMember.objects.create(
                    workspace=cls.workspace, user=actor, role=workspace_role,
                )
        cls.other_profile = create_profile_with_owner(
            name="Other Hierarchy Profile", owner=cls.other_owner,
        )
        cls.foreign_workspace = Workspace.objects.create(
            profile=cls.other_profile, owner=cls.other_owner,
            name="Foreign Hierarchy Workspace", period=date(2026, 10, 1),
        )

    def scope(self):
        return {"profile_id": self.profile.id, "workspace_id": self.workspace.id}

    def task(self, title="Hierarchy Task", **values):
        return create_task(actor=self.owner, title=title, **self.scope(), **values)

    def change(self, task, **values):
        return update_task(actor=self.owner, task_id=task.id, **self.scope(), **values)

    def test_foreign_task_id_cannot_be_updated_through_local_scope(self):
        foreign = create_task(
            actor=self.other_owner, profile_id=self.other_profile.id,
            workspace_id=self.foreign_workspace.id, title="Foreign Task",
        )
        with self.assertRaises(TenantAccessNotFound):
            self.change(foreign, priority=Task.Priority.URGENT)
        foreign.refresh_from_db()
        self.assertEqual(foreign.priority, Task.Priority.MEDIUM)

    def test_inactive_account_profile_or_workspace_membership_fails_closed(self):
        task = self.task()
        predicates = (
            (User.objects.filter(pk=self.workspace_admin.pk), "is_active"),
            (ProfileMembership.objects.filter(profile=self.profile,
                                              user=self.workspace_admin), "is_active"),
            (WorkspaceMember.objects.filter(workspace=self.workspace,
                                            user=self.workspace_admin), "is_active"),
        )
        for queryset, field in predicates:
            queryset.update(**{field: False})
            self.workspace_admin.refresh_from_db()
            with self.subTest(model=queryset.model.__name__):
                with self.assertRaises(TenantAccessNotFound):
                    update_task(actor=self.workspace_admin, task_id=task.id,
                                priority=Task.Priority.HIGH,
                                **self.scope())
            queryset.update(**{field: True})
            self.workspace_admin.refresh_from_db()

    def test_aware_deadline_roundtrips_and_can_be_cleared(self):
        deadline = datetime(2026, 10, 25, 20, 30,
                            tzinfo=datetime_timezone(timedelta(hours=7)))
        task = self.task(deadline=deadline)
        task.refresh_from_db()
        self.assertEqual(task.deadline, deadline.astimezone(datetime_timezone.utc))
        self.assertIsNotNone(task.deadline.utcoffset())
        self.change(task, deadline=None)
        task.refresh_from_db()
        self.assertIsNone(task.deadline)

    def test_naive_malformed_and_utc_overflow_deadlines_are_rejected(self):
        task = self.task()
        invalid_deadlines = (
            datetime(2026, 10, 25, 12),
            "invalid-datetime",
            datetime(1, 1, 1, tzinfo=datetime_timezone(timedelta(hours=14))),
        )
        for deadline in invalid_deadlines:
            with self.subTest(deadline=deadline):
                with self.assertRaises(ValidationError):
                    self.change(task, deadline=deadline)
        task.refresh_from_db()
        self.assertIsNone(task.deadline)

    def test_invalid_priority_does_not_mutate_or_audit(self):
        task = self.task()
        before = AuditLog.objects.filter(action="task.updated").count()
        with self.assertRaises(ValidationError):
            self.change(task, priority="CRITICAL")
        with self.assertRaises(ValidationError):
            self.task(priority="CRITICAL")
        task.refresh_from_db()
        self.assertEqual(task.priority, Task.Priority.MEDIUM)
        self.assertEqual(AuditLog.objects.filter(action="task.updated").count(), before)
