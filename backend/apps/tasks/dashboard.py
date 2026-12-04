"""Bounded read projection for the signed-in user's workspace overview."""
from datetime import timedelta

from django.db.models import Case, Count, Exists, F, OuterRef, Q, Value, When
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from rest_framework import generics, serializers
from rest_framework.response import Response

from apps.workspace.access import profiles_visible_to
from apps.workspace.models import Profile, ProfileMembership, Workspace, WorkspaceMember
from apps.workspace.permissions import HasActiveTenantIdentity
from apps.workspace.serializers import StrictInputSerializer

from .access import readable_tasks_in_workspaces
from .models import Task


PREVIEW_SIZE = 3
RECENT_LIMIT = 20
DUE_SOON = timedelta(hours=72)


def dashboard_tasks(user, profiles):
    membership = ProfileMembership.objects.filter(
        profile_id=OuterRef("profile_id"), user_id=user.pk, user__is_active=True, is_active=True,
    )
    workspace_membership = WorkspaceMember.objects.filter(
        workspace_id=OuterRef("pk"), user_id=user.pk, is_active=True,
        role__in=(WorkspaceMember.Role.ADMIN, WorkspaceMember.Role.MEMBER, WorkspaceMember.Role.VIEWER),
    )
    workspaces = Workspace.objects.filter(
        profile_id__in=profiles.values("pk"), status=Workspace.Status.ACTIVE, profile__status=Profile.Status.ACTIVE,
    ).alias(
        _profile_manager=Exists(membership.filter(role__in=(ProfileMembership.Role.OWNER, ProfileMembership.Role.ADMIN))),
        _profile_member=Exists(membership.filter(role=ProfileMembership.Role.MEMBER)),
        _workspace_member=Exists(workspace_membership),
    ).filter(Q(_profile_manager=True) | Q(_profile_member=True, _workspace_member=True))
    return readable_tasks_in_workspaces(workspaces.values("pk"), user.pk, include_unstarted=True).exclude(
        status__in=(Task.Status.COMPLETED, Task.Status.CANCELLED),
    )


def dashboard_summary(user, *, recent, attention):
    profiles = profiles_visible_to(user)
    now = timezone.now()
    overdue = Q(deadline__lt=now)
    filters = {
        "to_start": Q(status=Task.Status.ASSIGNED),
        "working": Q(status=Task.Status.WORKING),
        "due_soon": Q(deadline__gte=now, deadline__lte=now + DUE_SOON),
    }
    tasks = dashboard_tasks(user, profiles)
    counts = tasks.aggregate(**{key: Count("pk", filter=condition) for key, condition in filters.items()})
    attention_filter = filters[attention] if attention else overdue | filters["due_soon"] | filters["to_start"]
    selected_tasks = tasks.filter(attention_filter).order_by(
        Case(When(overdue, then=Value(0)), When(filters["due_soon"], then=Value(1)), default=Value(2)),
        F("deadline").asc(nulls_last=True), "pk",
    ).values(
        "id", "title", "status", "deadline", "workspace_id", profile_id=F("workspace__profile_id"),
        workspace_name=F("workspace__name"), profile_name=F("workspace__profile__name"),
    )[:PREVIEW_SIZE]

    # Only rank IDs inside the live Profile list. Preserve its default order
    # for organizations with no local visit history.
    fallback_order = ("created_at", "pk")
    order = fallback_order
    if recent:
        visits = Case(*(When(pk=pk, then=Value(index)) for index, pk in enumerate(dict.fromkeys(recent))), default=Value(RECENT_LIMIT))
        order = (visits, *fallback_order)
    organizations = profiles.order_by(*order).values("id", "name", "status")[:PREVIEW_SIZE]
    return {"profiles": list(organizations), "counts": counts, "attention": list(selected_tasks)}


class DashboardQuerySerializer(StrictInputSerializer):
    recent = serializers.ListField(child=serializers.UUIDField(), max_length=RECENT_LIMIT, required=False)
    attention = serializers.ChoiceField(choices=("to_start", "working", "due_soon"), required=False)


@method_decorator(never_cache, name="dispatch")
class DashboardView(generics.GenericAPIView):
    serializer_class = DashboardQuerySerializer
    permission_classes = (HasActiveTenantIdentity,)
    http_method_names = ("get", "head", "options")

    def get(self, request):
        params = request.query_params.dict()
        if "recent" in params:
            params["recent"] = request.query_params.getlist("recent")
        serializer = self.get_serializer(data=params)
        serializer.is_valid(raise_exception=True)
        return Response(dashboard_summary(
            request.user, recent=serializer.validated_data.get("recent", []),
            attention=serializer.validated_data.get("attention"),
        ))
