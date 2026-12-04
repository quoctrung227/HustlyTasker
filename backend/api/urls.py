from django.urls import include, path

from apps.tasks.dashboard import DashboardView

from .views import HealthCheckView


urlpatterns = [
    path("v1/dashboard/", DashboardView.as_view(), name="dashboard"),
    path("v1/", include("apps.trash.urls")),
    path(
        "auth/",
        include("apps.accounts.urls"),
    ),

    path(
        "health/",
        HealthCheckView.as_view(),
        name="health",
    ),

    path(
        "v1/",
        include("apps.workspace.urls"),
    ),

    path(
        "v1/",
        include("apps.tasks.urls"),
    ),
    path(
        "v1/",
        include("apps.tasks.analytics_urls"),
    ),
    path(
        "v1/",
        include("apps.notifications.urls"),
    ),
    path(
        "v1/",
        include("apps.ai.urls"),
    ),
]
