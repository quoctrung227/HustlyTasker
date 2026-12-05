from datetime import datetime, timedelta, timezone as datetime_timezone

from django.core.exceptions import ValidationError
from django.core.validators import MaxLengthValidator, MinValueValidator, URLValidator
from django.db import models
from django.utils import timezone

from apps.common.models import BaseModel
from apps.accounts.models import User
from apps.workspace.models import Workspace

from .brief import (
    TASK_BRIEF_URL_FIELDS,
    normalize_task_compensation,
    normalize_task_reference,
)
from .estimates import MAX_ESTIMATED_HOURS, MIN_ESTIMATED_HOURS, normalize_task_estimated_hours


class Task(BaseModel):

    deleted_at = models.DateTimeField(null=True, blank=True, editable=False)
    deleted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="+", editable=False)
    purge_after = models.DateTimeField(null=True, blank=True, editable=False)

    class Status(models.TextChoices):
        PENDING = "PENDING"
        ASSIGNED = "ASSIGNED"
        WORKING = "WORKING"
        REVIEW = "REVIEW"
        COMPLETED = "COMPLETED"
        CANCELLED = "CANCELLED"


    class Priority(models.TextChoices):
        LOW = "LOW"
        MEDIUM = "MEDIUM"
        HIGH = "HIGH"
        URGENT = "URGENT"


    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name="tasks"
    )



    title = models.CharField(
        max_length=255
    )


    description = models.TextField(
        blank=True,
        null=True
    )


    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )


    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )


    deadline = models.DateTimeField(
        blank=True,
        null=True
    )

    estimated_hours = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True, editable=False)

    raw_video_url = models.URLField(
        max_length=2048, null=True, blank=True,
        validators=[URLValidator(schemes=("http", "https"))],
    )
    reference_video_url = models.URLField(
        max_length=2048, null=True, blank=True,
        validators=[URLValidator(schemes=("http", "https"))],
    )
    template_project_url = models.URLField(
        max_length=2048, null=True, blank=True,
        validators=[URLValidator(schemes=("http", "https"))],
    )
    script_url = models.URLField(
        max_length=2048, null=True, blank=True,
        validators=[URLValidator(schemes=("http", "https"))],
    )
    estimated_compensation_vnd = models.DecimalField(
        max_digits=18, decimal_places=0, null=True, blank=True,
        validators=[MinValueValidator(0)],
    )


    created_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="created_tasks"
    )


    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(models.Q(deleted_at__isnull=True, purge_after__isnull=True, deleted_by__isnull=True)
                           | models.Q(deleted_at__isnull=False, purge_after__isnull=False,
                                      purge_after=models.F("deleted_at") + timedelta(days=30))),
                name="task_trash_metadata_valid",
            ),
            models.CheckConstraint(
                condition=models.Q(
                    status__in=(
                        "PENDING",
                        "ASSIGNED",
                        "WORKING",
                        "REVIEW",
                        "COMPLETED",
                        "CANCELLED",
                    )
                ),
                name="task_valid_status",
            ),
            models.CheckConstraint(
                condition=models.Q(
                    priority__in=(
                        "LOW",
                        "MEDIUM",
                        "HIGH",
                        "URGENT",
                    )
                ),
                name="task_valid_priority",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(estimated_compensation_vnd__isnull=True)
                    | models.Q(estimated_compensation_vnd__gte=0)
                ),
                name="task_compensation_vnd_nonnegative",
            ),
            models.CheckConstraint(
                condition=(models.Q(estimated_hours__isnull=True)
                           | models.Q(estimated_hours__gte=MIN_ESTIMATED_HOURS, estimated_hours__lte=MAX_ESTIMATED_HOURS)),
                name="task_estimated_hours_range",
            ),
        ]
        indexes = [
            models.Index(fields=("purge_after", "id"), condition=models.Q(deleted_at__isnull=False), name="task_trash_due_idx"),
            models.Index(
                fields=("workspace", "status", "-created_at"),
                name="task_ws_status_created_idx",
            ),
        ]

    def clean_fields(self, exclude=None):
        # Validate raw Python inputs before DecimalField can coerce a float.
        # Respect Django's deferred-field/exclude contract.
        excluded = set(exclude or ())
        for field in TASK_BRIEF_URL_FIELDS:
            if field not in excluded and field in self.__dict__:
                setattr(self, field, normalize_task_reference(getattr(self, field), field=field))
        if "estimated_compensation_vnd" not in excluded and "estimated_compensation_vnd" in self.__dict__:
            self.estimated_compensation_vnd = normalize_task_compensation(
                self.estimated_compensation_vnd, allow_decimal=True,
            )
        if "estimated_hours" not in excluded and "estimated_hours" in self.__dict__:
            self.estimated_hours = normalize_task_estimated_hours(self.estimated_hours)
        super().clean_fields(exclude=exclude)

    def clean(self):
        super().clean()
        if self.deadline is not None:
            if not isinstance(self.deadline, datetime) or not timezone.is_aware(self.deadline):
                raise ValidationError({"deadline": "Use a timezone-aware datetime."})
            try:
                self.deadline.astimezone(datetime_timezone.utc)
            except (OverflowError, ValueError):
                raise ValidationError({"deadline": "Datetime is outside the supported range."}) from None

    def __str__(self):
        return self.title



class TaskAssignment(BaseModel):

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="assignments"
    )


    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="assigned_tasks"
    )


    is_active = models.BooleanField(
        default=True,
        help_text="Only the current Task assignment may be active.",
    )


    assigned_at = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:
        unique_together = (
            "task",
            "user"
        )
        constraints = [
            models.UniqueConstraint(
                fields=("task",),
                condition=models.Q(is_active=True),
                name="uniq_active_task_assignment",
            ),
        ]
        indexes = [
            models.Index(
                fields=("task", "is_active", "-assigned_at"),
                name="task_active_assigned_idx",
            ),
        ]



class TaskComment(BaseModel):

    CONTENT_MAX_LENGTH = 4000

    task = models.ForeignKey(
        Task,
        on_delete=models.PROTECT,
        related_name="comments"
    )


    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="task_comments"
    )


    content = models.TextField(validators=[MaxLengthValidator(CONTENT_MAX_LENGTH)])

    edited_at = models.DateTimeField(blank=True, null=True)
    deleted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(edited_at__isnull=True) | models.Q(edited_at__gte=models.F("created_at")),
                name="comment_edit_after_create",
            ),
            models.CheckConstraint(
                condition=models.Q(deleted_at__isnull=True) | models.Q(deleted_at__gte=models.F("created_at")),
                name="comment_delete_after_create",
            ),
        ]
        indexes = [
            models.Index(fields=("task", "created_at", "id"), name="comment_task_created_id_idx"),
        ]


    def __str__(self):
        return f"Task comment {self.pk}"
