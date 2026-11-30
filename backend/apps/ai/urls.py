from django.urls import path

from .api import ProposalConfirmView, ProposalDetailView, ProposalGenerateView, ProposalRejectView
from .feedback_api import FeedbackAnalyzeView
from .video_api import VideoAnalysisDetailView, VideoAnalysisListView, VideoAnalysisProposeView


app_name = "ai"

_prefix = "profiles/<str:profile_id>/workspaces/<str:workspace_id>/ai/task-proposals/"
_video_prefix = "profiles/<str:profile_id>/workspaces/<str:workspace_id>/ai/video-analyses/"

urlpatterns = [
    path("profiles/<str:profile_id>/workspaces/<str:workspace_id>/tasks/<str:task_id>/ai/feedback-analysis/",
         FeedbackAnalyzeView.as_view(), name="feedback-analyze"),
    path(_prefix, ProposalGenerateView.as_view(), name="proposal-generate"),
    path(f"{_prefix}<str:proposal_id>/", ProposalDetailView.as_view(), name="proposal-detail"),
    path(f"{_prefix}<str:proposal_id>/confirm/", ProposalConfirmView.as_view(), name="proposal-confirm"),
    path(f"{_prefix}<str:proposal_id>/reject/", ProposalRejectView.as_view(), name="proposal-reject"),
    path(_video_prefix, VideoAnalysisListView.as_view(), name="video-analysis-list"),
    path(f"{_video_prefix}<uuid:analysis_id>/", VideoAnalysisDetailView.as_view(), name="video-analysis-detail"),
    path(f"{_video_prefix}<uuid:analysis_id>/propose/", VideoAnalysisProposeView.as_view(), name="video-analysis-propose"),
]
