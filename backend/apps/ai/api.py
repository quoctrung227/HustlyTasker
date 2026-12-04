"""Authenticated, tenant-scoped task proposal transport."""

import json
from collections.abc import Mapping
from decimal import Decimal, InvalidOperation
from uuid import UUID

from django.conf import settings
from django.core.serializers.json import DjangoJSONEncoder
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters, sensitive_variables
from rest_framework import serializers, status
from rest_framework.exceptions import ParseError
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from apps.tasks.permissions import CanManageWorkspaceTasks
from apps.workspace.serializers import StrictInputSerializer
from apps.workspace.views import TenantApiViewMixin

from . import durable_services
from .contracts import ValidationLimits
from .errors import AIError
from .groq_adapter import GroqRateLimitedError
from .live_runtime import live_selected
from .validation import validate_generator_input


MAX_REQUEST_BYTES = 32 * 1024


class BoundedStrictJSONParser(JSONParser):
    """Bound before parsing; never include input or unknown keys in failures."""

    parse_float = float

    @sensitive_variables("raw", "data")
    def parse(self, stream, media_type=None, parser_context=None):
        raw = stream.read(MAX_REQUEST_BYTES + 1)
        if len(raw) > MAX_REQUEST_BYTES:
            raise ParseError("Request body exceeds the allowed size.")

        def unique_object(pairs):
            result = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError()
                result[key] = value
            return result

        def reject_constant(value):
            raise ValueError()

        try:
            data = json.loads(
                raw.decode("utf-8"),
                object_pairs_hook=unique_object,
                parse_constant=reject_constant,
                parse_float=self.parse_float,
            )
        except (UnicodeError, ValueError, InvalidOperation, RecursionError):
            raise ParseError("Invalid JSON request.") from None
        return data


class ConfirmJSONParser(BoundedStrictJSONParser):
    # Accept older clients that send a JSON number without losing its precision.
    parse_float = Decimal


class SafeAIInputSerializer(StrictInputSerializer):
    """Reuse strict-field convention without reflecting unknown field names."""

    def to_internal_value(self, data):
        if not isinstance(data, Mapping) or any(
            type(key) is not str or key not in self.fields for key in data
        ):
            raise serializers.ValidationError({
                "non_field_errors": ["Only the documented request fields are allowed."],
            })
        return super().to_internal_value(data)


class GenerateProposalSerializer(SafeAIInputSerializer):
    scenario_id = serializers.CharField(max_length=80, trim_whitespace=False)
    brief = serializers.CharField(
        required=False, max_length=6000, allow_blank=False, trim_whitespace=False,
    )

    @sensitive_variables("data")
    def to_internal_value(self, data):
        if isinstance(data, Mapping) and "scenario_id" in data and type(data["scenario_id"]) is not str:
            raise serializers.ValidationError({"scenario_id": ["A scenario identifier is required."]})
        if isinstance(data, Mapping) and "brief" in data and type(data["brief"]) is not str:
            raise serializers.ValidationError({"brief": ["A synthetic text brief is required."]})
        return super().to_internal_value(data)

    @sensitive_variables("value")
    def validate_brief(self, value):
        # Reuse the bounded text contract; this does not turn the fixture into AI.
        return validate_generator_input({"brief": value}, ValidationLimits()).brief


class ConfirmProposalSerializer(SafeAIInputSerializer):
    proposal_revision = serializers.IntegerField(min_value=1)
    confirmed = serializers.BooleanField()
    payload = serializers.JSONField(encoder=DjangoJSONEncoder)

    def to_internal_value(self, data):
        if isinstance(data, Mapping):
            if "proposal_revision" in data and type(data["proposal_revision"]) is not int:
                raise serializers.ValidationError({"proposal_revision": ["A positive integer is required."]})
            if "confirmed" in data and (type(data["confirmed"]) is not bool or data["confirmed"] is not True):
                raise serializers.ValidationError({"confirmed": ["Explicit confirmation is required."]})
            if "payload" in data and type(data["payload"]) is not dict:
                raise serializers.ValidationError({"payload": ["A task-plan object is required."]})
        return super().to_internal_value(data)


class LiveGenerateProposalSerializer(SafeAIInputSerializer):
    brief = serializers.CharField(max_length=6000, trim_whitespace=False)
    task_count = serializers.IntegerField(required=False, min_value=1, max_value=20)
    target_deadline = serializers.CharField(required=False, allow_null=True, max_length=40, trim_whitespace=False)

    @sensitive_variables("data")
    def to_internal_value(self, data):
        if isinstance(data, Mapping):
            if "brief" in data and type(data["brief"]) is not str:
                raise serializers.ValidationError({"brief": ["A text brief is required."]})
            if "task_count" in data and type(data["task_count"]) is not int:
                raise serializers.ValidationError({"task_count": ["Enter a whole number from 1 to 20."]})
            if "target_deadline" in data and data["target_deadline"] is not None and type(data["target_deadline"]) is not str:
                raise serializers.ValidationError({"target_deadline": ["Enter a date and time with a time zone."]})
        return super().to_internal_value(data)


class RejectProposalSerializer(SafeAIInputSerializer):
    proposal_revision = serializers.IntegerField(min_value=1)

    def to_internal_value(self, data):
        if isinstance(data, Mapping) and "proposal_revision" in data and type(data["proposal_revision"]) is not int:
            raise serializers.ValidationError({"proposal_revision": ["A positive integer is required."]})
        return super().to_internal_value(data)


class FixtureGenerationMinuteThrottle(UserRateThrottle):
    """Process-cache attempt limit, not a shared multi-worker quota guarantee."""

    scope = "ai_fixture_generation_minute"
    rate = "3/minute"


class FixtureGenerationDayThrottle(UserRateThrottle):
    scope = "ai_fixture_generation_day"

    def get_rate(self):
        return f"{settings.AI_API_DAILY_REQUEST_LIMIT}/day"


class ProposalApiMixin(TenantApiViewMixin):
    permission_classes = (CanManageWorkspaceTasks,)
    parser_classes = (BoundedStrictJSONParser,)

    def handle_exception(self, exc):
        if isinstance(exc, AIError):
            code = exc.code.value
            code_status = {
                "AI_DISABLED": status.HTTP_503_SERVICE_UNAVAILABLE,
                "AI_NOT_CONFIGURED": status.HTTP_503_SERVICE_UNAVAILABLE,
                "AI_MIGRATION_REQUIRED": status.HTTP_503_SERVICE_UNAVAILABLE,
                "VIDEO_DECODER_UNAVAILABLE": status.HTTP_503_SERVICE_UNAVAILABLE,
                "VIDEO_PROCESSING_TIMEOUT": status.HTTP_504_GATEWAY_TIMEOUT,
                "VIDEO_TOO_LARGE": status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                "VIDEO_ANALYSIS_FAILED": status.HTTP_502_BAD_GATEWAY,
                "PERMISSION_DENIED": status.HTTP_403_FORBIDDEN,
                "NOT_FOUND": status.HTTP_404_NOT_FOUND,
                "IDEMPOTENCY_CONFLICT": status.HTTP_409_CONFLICT,
                "ALREADY_CONFIRMED": status.HTTP_409_CONFLICT,
                "ALREADY_DISPATCHED": status.HTTP_409_CONFLICT,
                "STALE_PROPOSAL": status.HTTP_409_CONFLICT,
                "STALE_CONTEXT": status.HTTP_409_CONFLICT,
                "EXPIRED": status.HTTP_410_GONE,
                "RECOVERY_EXPIRED": status.HTTP_410_GONE,
                "RATE_LIMITED": status.HTTP_429_TOO_MANY_REQUESTS,
                "BUDGET_EXCEEDED": status.HTTP_429_TOO_MANY_REQUESTS,
                "PROVIDER_UNAVAILABLE": status.HTTP_503_SERVICE_UNAVAILABLE,
                "PROVIDER_TIMEOUT": status.HTTP_504_GATEWAY_TIMEOUT,
                "INVALID_PROVIDER_RESPONSE": status.HTTP_502_BAD_GATEWAY,
                "AI_REFUSED": status.HTTP_422_UNPROCESSABLE_ENTITY,
            }
            public = exc.as_public_error()
            response = Response({
                "detail": public["message"],
                "code": public["code"],
                "fields": {name: [public["message"]] for name in public["fields"]},
            }, status=code_status.get(code, status.HTTP_400_BAD_REQUEST))
            if isinstance(exc, GroqRateLimitedError) and exc.retry_after_seconds is not None:
                response["Retry-After"] = str(exc.retry_after_seconds)
            return response
        return super().handle_exception(exc)

    def idempotency_key(self):
        raw = self.request.headers.get("Idempotency-Key")
        try:
            if type(raw) is not str or len(raw) > 64:
                raise ValueError()
            return UUID(raw)
        except (ValueError, TypeError, AttributeError):
            raise serializers.ValidationError({
                "idempotency_key": ["A valid Idempotency-Key UUID header is required."],
            }) from None

    def scope_kwargs(self):
        return {
            "actor": self.request.user,
            "profile_id": self.kwargs["profile_id"],
            "workspace_id": self.kwargs["workspace_id"],
        }


@method_decorator(never_cache, name="dispatch")
@method_decorator(sensitive_post_parameters("payload", "brief"), name="dispatch")
class ProposalGenerateView(ProposalApiMixin, APIView):
    http_method_names = ("post", "options")
    throttle_classes = (FixtureGenerationMinuteThrottle, FixtureGenerationDayThrottle)

    def get_throttles(self):
        # Read-only capability discovery must not consume generation attempts.
        if self.request.method == "OPTIONS":
            return []
        return super().get_throttles()

    def options(self, request, *args, **kwargs):
        # Existing permission checks run before this standard metadata response.
        response = super().options(request, *args, **kwargs)
        response.data["ai"] = durable_services.generator_metadata()
        return response

    @sensitive_variables("serializer", "proposal")
    def post(self, request, **kwargs):
        if live_selected():
            serializer = LiveGenerateProposalSerializer(data=request.data)
            generate = durable_services.generate_live_proposal
        else:
            serializer = GenerateProposalSerializer(data=request.data)
            generate = durable_services.generate_proposal
        serializer.is_valid(raise_exception=True)
        proposal, replayed = generate(
            **self.scope_kwargs(), idempotency_key=self.idempotency_key(),
            **serializer.validated_data,
        )
        return Response(durable_services.serialize_proposal(proposal), status=(
            status.HTTP_200_OK if replayed else status.HTTP_201_CREATED
        ))


@method_decorator(never_cache, name="dispatch")
class ProposalDetailView(ProposalApiMixin, APIView):
    http_method_names = ("get", "head", "options")

    def get(self, request, **kwargs):
        proposal = durable_services.retrieve_proposal(
            **self.scope_kwargs(), proposal_id=kwargs["proposal_id"],
        )
        return Response(durable_services.serialize_proposal(proposal))


@method_decorator(never_cache, name="dispatch")
@method_decorator(sensitive_post_parameters("payload"), name="dispatch")
class ProposalConfirmView(ProposalApiMixin, APIView):
    http_method_names = ("post", "options")
    parser_classes = (ConfirmJSONParser,)

    def post(self, request, **kwargs):
        serializer = ConfirmProposalSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        proposal, replayed = durable_services.confirm_proposal(
            **self.scope_kwargs(), proposal_id=kwargs["proposal_id"],
            idempotency_key=self.idempotency_key(), **serializer.validated_data,
        )
        return Response(durable_services.serialize_proposal(proposal), status=(
            status.HTTP_200_OK if replayed else status.HTTP_201_CREATED
        ))


@method_decorator(never_cache, name="dispatch")
class ProposalRejectView(ProposalApiMixin, APIView):
    http_method_names = ("post", "options")

    def post(self, request, **kwargs):
        serializer = RejectProposalSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        proposal = durable_services.reject_proposal(
            **self.scope_kwargs(), proposal_id=kwargs["proposal_id"], **serializer.validated_data,
        )
        return Response(durable_services.serialize_proposal(proposal))
