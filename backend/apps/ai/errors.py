"""Static errors safe to expose without confidential payloads or provider text."""

from enum import Enum


class ErrorCode(str, Enum):
    AI_DISABLED = "AI_DISABLED"
    AI_NOT_CONFIGURED = "AI_NOT_CONFIGURED"
    AI_MIGRATION_REQUIRED = "AI_MIGRATION_REQUIRED"
    ALREADY_DISPATCHED = "ALREADY_DISPATCHED"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INPUT_TOO_LARGE = "INPUT_TOO_LARGE"
    VIDEO_DECODER_UNAVAILABLE = "VIDEO_DECODER_UNAVAILABLE"
    VIDEO_INVALID = "VIDEO_INVALID"
    VIDEO_TOO_LARGE = "VIDEO_TOO_LARGE"
    VIDEO_TOO_LONG = "VIDEO_TOO_LONG"
    VIDEO_PROCESSING_TIMEOUT = "VIDEO_PROCESSING_TIMEOUT"
    VIDEO_ANALYSIS_FAILED = "VIDEO_ANALYSIS_FAILED"
    PROVIDER_UNAVAILABLE = "PROVIDER_UNAVAILABLE"
    PROVIDER_TIMEOUT = "PROVIDER_TIMEOUT"
    INVALID_PROVIDER_RESPONSE = "INVALID_PROVIDER_RESPONSE"
    RATE_LIMITED = "RATE_LIMITED"
    BUDGET_EXCEEDED = "BUDGET_EXCEEDED"
    PERMISSION_DENIED = "PERMISSION_DENIED"
    NOT_FOUND = "NOT_FOUND"
    STALE_CONTEXT = "STALE_CONTEXT"
    CANCELLED = "CANCELLED"
    AI_REFUSED = "AI_REFUSED"
    IDEMPOTENCY_CONFLICT = "IDEMPOTENCY_CONFLICT"
    ALREADY_CONFIRMED = "ALREADY_CONFIRMED"
    STALE_PROPOSAL = "STALE_PROPOSAL"
    EXPIRED = "EXPIRED"
    RECOVERY_EXPIRED = "RECOVERY_EXPIRED"


_MESSAGES = {
    ErrorCode.AI_DISABLED: "AI processing is disabled for this operation.",
    ErrorCode.AI_NOT_CONFIGURED: "The live AI provider has not been configured.",
    ErrorCode.AI_MIGRATION_REQUIRED: "The live AI database schema is not ready.",
    ErrorCode.ALREADY_DISPATCHED: "This request has already been dispatched.",
    ErrorCode.VALIDATION_ERROR: "The supplied input is not valid.",
    ErrorCode.INPUT_TOO_LARGE: "The supplied input exceeds the provider input limit.",
    ErrorCode.VIDEO_DECODER_UNAVAILABLE: "The isolated video decoder is unavailable.",
    ErrorCode.VIDEO_INVALID: "The video is invalid or its codec is unsupported.",
    ErrorCode.VIDEO_TOO_LARGE: "The uploaded video exceeds the file size limit.",
    ErrorCode.VIDEO_TOO_LONG: "The video exceeds the duration limit.",
    ErrorCode.VIDEO_PROCESSING_TIMEOUT: "Video processing exceeded its time limit.",
    ErrorCode.VIDEO_ANALYSIS_FAILED: "The video analysis did not complete.",
    ErrorCode.PROVIDER_UNAVAILABLE: "The provider is unavailable.",
    ErrorCode.PROVIDER_TIMEOUT: "The provider deadline was exceeded.",
    ErrorCode.INVALID_PROVIDER_RESPONSE: "The provider response is not valid.",
    ErrorCode.RATE_LIMITED: "The request limit was reached.",
    ErrorCode.BUDGET_EXCEEDED: "The configured spending limit was reached.",
    ErrorCode.PERMISSION_DENIED: "The operation is not authorized.",
    ErrorCode.NOT_FOUND: "The requested resource is not available in this tenant scope.",
    ErrorCode.STALE_CONTEXT: "The authorized context has changed.",
    ErrorCode.CANCELLED: "The operation was cancelled.",
    ErrorCode.AI_REFUSED: "No usable proposal was returned.",
    ErrorCode.IDEMPOTENCY_CONFLICT: "This request key was already used for a different operation body.",
    ErrorCode.ALREADY_CONFIRMED: "This proposal has already been confirmed.",
    ErrorCode.STALE_PROPOSAL: "The proposal revision is no longer current.",
    ErrorCode.EXPIRED: "The proposal is no longer available for confirmation.",
    ErrorCode.RECOVERY_EXPIRED: "The confirmation recovery window has ended.",
}

_FIELD_NAMES = frozenset({
    "brief", "target_deadline", "reference_time", "timezone", "source_refs",
    "focus", "sources", "scope", "task_id", "contract_version", "tasks",
    "local_ref", "parent_ref", "title", "description", "priority",
    "proposed_deadline", "notes", "assumptions", "warnings", "summary",
    "issues", "suggested_actions", "uncertainty", "category", "action",
    "rationale", "limits", "control", "scenario_id", "payload",
    "proposal_revision", "confirmed", "idempotency_key",
    "feedback_text", "task_count", "estimated_hours", "video", "share_consent", "observations", "requirements",
    "accept_partial",
})


class AIError(Exception):
    """No caller-controlled text, unknown field names or identifiers in errors."""

    def __init__(self, code: ErrorCode, *, fields: tuple[str, ...] = ()):
        if not isinstance(code, ErrorCode):
            code = ErrorCode.INVALID_PROVIDER_RESPONSE
        self.code = code
        self.message = _MESSAGES[code]
        self.fields = tuple(sorted({
            name for name in fields if type(name) is str and name in _FIELD_NAMES
        }))
        super().__init__(self.message)

    def __repr__(self):
        return f"AIError(code={self.code.value!r}, fields={self.fields!r})"

    def as_public_error(self):
        """Transport-neutral data; HTTP/client mapping is a future code slice."""
        return {"code": self.code.value, "message": self.message, "fields": self.fields}


class InvalidFrameObservations(AIError):
    """The frame completion has malformed or invalid observation content."""

    def __init__(self):
        super().__init__(ErrorCode.INVALID_PROVIDER_RESPONSE)
