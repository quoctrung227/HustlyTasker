"""Protected multipart upload and structured video result transport."""

from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters, sensitive_variables
from rest_framework import status
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .api import FixtureGenerationDayThrottle, FixtureGenerationMinuteThrottle, ProposalApiMixin
from .durable_services import serialize_proposal
from .errors import AIError, ErrorCode
from . import video_services


@method_decorator(never_cache, name="dispatch")
@method_decorator(sensitive_post_parameters(), name="dispatch")
class VideoAnalysisListView(ProposalApiMixin, APIView):
    http_method_names = ("post", "options")
    parser_classes = (MultiPartParser,)
    throttle_classes = (FixtureGenerationMinuteThrottle, FixtureGenerationDayThrottle)

    def dispatch(self, request, *args, **kwargs):
        if request.method == "POST":
            # SessionAuthentication's CSRF check may parse multipart before
            # `post`. Bound the envelope first and keep an ingress size limit
            # on servers which spool requests before calling Django.
            raw = request.META.get("CONTENT_LENGTH", "") or ""
            size = int(raw) if type(raw) is str and 0 < len(raw) <= 16 and raw.isascii() and raw.isdecimal() else None
            if size is None or size <= 0:
                response = JsonResponse({"detail": "A bounded multipart request is required.",
                                         "code": ErrorCode.VIDEO_INVALID.value}, status=400)
                response["Cache-Control"] = "no-store"
                return response
            if size > video_services.max_upload_bytes() + 65536:
                response = JsonResponse({"detail": "The upload exceeds the allowed size.",
                                         "code": ErrorCode.VIDEO_TOO_LARGE.value}, status=413)
                response["Cache-Control"] = "no-store"
                return response
        return super().dispatch(request, *args, **kwargs)

    def get_throttles(self):
        return [] if self.request.method == "OPTIONS" else super().get_throttles()

    def options(self, request, *args, **kwargs):
        return Response({"video_analysis": video_services.availability()})

    @sensitive_variables()
    def post(self, request, **kwargs):
        key = self.idempotency_key()
        data = request.data
        if (set(data) != {"video", "share_consent"} or len(request.FILES.getlist("video")) != 1
                or len(data.getlist("video")) != 1 or data.getlist("share_consent") != ["true"]):
            raise AIError(ErrorCode.VALIDATION_ERROR, fields=("video", "share_consent"))
        row, replayed = video_services.analyze_video(upload=request.FILES["video"], idempotency_key=key,
                                                     **self.scope_kwargs())
        return Response(video_services.serialize_analysis(row),
                        status=status.HTTP_200_OK if replayed else status.HTTP_201_CREATED)


@method_decorator(never_cache, name="dispatch")
class VideoAnalysisDetailView(ProposalApiMixin, APIView):
    http_method_names = ("get", "head", "options")

    @sensitive_variables()
    def get(self, request, **kwargs):
        row = video_services.get_analysis(analysis_id=kwargs["analysis_id"], **self.scope_kwargs())
        return Response(video_services.serialize_analysis(row))


@method_decorator(never_cache, name="dispatch")
@method_decorator(sensitive_post_parameters(), name="dispatch")
class VideoAnalysisProposeView(ProposalApiMixin, APIView):
    http_method_names = ("post", "options")
    throttle_classes = (FixtureGenerationMinuteThrottle, FixtureGenerationDayThrottle)

    @sensitive_variables()
    def post(self, request, **kwargs):
        proposal, replayed = video_services.synthesize_proposal(
            analysis_id=kwargs["analysis_id"], idempotency_key=self.idempotency_key(),
            payload=request.data, **self.scope_kwargs(),
        )
        return Response(serialize_proposal(proposal), status=status.HTTP_200_OK if replayed else status.HTTP_201_CREATED)
