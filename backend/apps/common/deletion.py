"""Explicit effective-deletion SQL scopes; archive and default managers stay intact."""
from django.db.models import Q


def _path(prefix, field):
    return f"{prefix.rstrip('_')}__{field}" if prefix else field


def profile_live_q(prefix=""):
    return Q(**{_path(prefix, "deleted_at__isnull"): True})


def workspace_live_q(prefix=""):
    return profile_live_q(prefix) & profile_live_q(_path(prefix, "profile"))


def task_live_q(prefix=""):
    return profile_live_q(prefix) & workspace_live_q(_path(prefix, "workspace"))
