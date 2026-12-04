"""Bound video draft requirements to the reviewed evidence and manager input."""

import json
import re
import unicodedata
from decimal import Decimal

from django.views.decorators.debug import sensitive_variables

from .errors import AIError, ErrorCode
from .live_generator import LIMITS, _parse_live_plan_data, _schema
from .provider_privacy import REDACTED, redact_provider_text
from .validation import _array, _enum, _object, _strict_json, _text


_HEX = re.compile(r"#(?:[\da-fA-F]{8}|[\da-fA-F]{6}|[\da-fA-F]{4}|[\da-fA-F]{3})\b")
_COLOR_PREFIX = re.compile(
    rf"(?i)(?:mã màu|mã hex|hex|xấp xỉ|gần đúng|ước lượng|chính xác|approx(?:imate(?:ly)?)?|exact(?:ly)?)"
    rf"\s*[:=]?\s*(?={_HEX.pattern})"
)
_COLOR_STUB = re.compile(
    r"(?:(?:mau|ma|nen|chu|vien|la|co|dung|gia tri|sac do|background|color|colour|is|has)\b[\s:=-]*)+"
)
_MEASURED_COLOR = re.compile(r"\b(?:do duoc|da do|lay mau tu|mau goc cua|pixel measured|measured (?:from|color|colour))\b")
_FRAME_REF = re.compile(r"\bF[0-9]+\b", re.IGNORECASE)
_NUMBER = r"(\d+(?:[.,]\d+)?)"
_FPS = re.compile(
    rf"\b{_NUMBER}\s*(?:fps|(?:khung(?: hinh)?|frames?)\s*(?:/|moi |per )\s*(?:s|giay|seconds?))\b"
    rf"|\b(?:fps|frame rate|toc do khung hinh)\s*[:=]?\s*{_NUMBER}\b"
)
_DURATION = re.compile(rf"\b{_NUMBER}\s*(?:giay|s|secs?|seconds?)\b")
_RESOLUTION = re.compile(r"\b(\d{2,4})\s*[x×]\s*(\d{2,4})\b")
_RESOLUTION_LABEL = re.compile(r"\b(720p|1080p|1440p|2160p|4k|8k)\b")
_CONTAINER = re.compile(r"\b(mp4|webm|mov|mkv|avi)\b")
_BITRATE = re.compile(rf"\b{_NUMBER}\s*([mk])(?:bps|bits?\s*/\s*s)\b")
_PLUGIN = re.compile(r"\b(twixtor|sapphire|red giant)\b")
_SOFTWARE = re.compile(r"\b(premiere(?: pro)?|after effects|capcut|davinci resolve|final cut(?: pro)?|blender)\b")
_MEASURE = re.compile(rf"\b{_NUMBER}\s*(px|pt|mm|cm|pixel(?:s)?)\b")
_GEOMETRY = re.compile(
    r"\b(cach deu|khoang cach bang nhau|doi xung (?:chinh xac|hoan hao)|"
    r"(?:le|canh) [\w ]{1,44} bang nhau|equidistant|evenly spaced|perfectly symmetrical)\b"
)
_INTENT = re.compile(r"\b(muc dich|nham [\w]+|de thu hut|ly do (?:su dung|chon)|intended to|designed to)\b")
_MOTION = r"(?:chuyen dong|di chuyen|dich chuyen|hoat hoa|motion|movement|mov(?:e|ing)|animate|animation)"
_TECHNIQUES = {
    "motion": rf"\b{_MOTION}\b",
    "vertical": rf"\b{_MOTION}\s+(?:theo (?:chieu|huong|truc) )?(?:doc|thang dung|len|xuong|vertically)\b|\bvertical\s+{_MOTION}\b",
    "horizontal": rf"\b{_MOTION}\s+(?:theo (?:chieu|huong|truc) )?(?:ngang|sang trai|sang phai|horizontally)\b|\bhorizontal\s+{_MOTION}\b",
    "slide": r"\b(?:truot|slide|sliding|scroll(?:ing)?)\b",
    "fade": r"\b(?:fade(?:[- ](?:in|out))?|crossfade|dissolve|mo dan|hien dan|mo chong)\b",
    "cut": r"\b(?:cat thang|cat canh|chuyen canh|cut|transition)\b",
    "zoom": r"\b(?:zoom|phong to|thu nho)\b",
    "pan": r"\b(?:camera pan|pan camera|lia may|quet may)\b",
    "keyframe": r"\b(?:key[ -]?frames?|khung khoa)\b",
    "easing": r"\b(?:easing|ease(?:[- ](?:in|out))?|tang toc dan|giam toc dan|bezier)\b",
    "plugin": rf"\bplug[ -]?in\b|{_PLUGIN.pattern}",
    "bitrate": rf"\bbit[ -]?rate\b|{_BITRATE.pattern}",
    "speed": r"\b(?:speed ramp|tua nhanh|tua cham|slow motion|time[- ]?lapse)\b",
}
_TECHNIQUES = {name: re.compile(pattern) for name, pattern in _TECHNIQUES.items()}
_FONT = re.compile(
    r"\b(arial|helvetica|consolas|times new roman|montserrat|roboto|verdana|calibri"
    r"|futura|gotham|inter|courier(?: new)?|poppins|open sans)\b"
)
_EXACT_FONT = re.compile(r"\b(?:font|phong chu)\s+(?:ten|chinh xac)\b")
_FONT_COMPARISON = re.compile(r"\b(?:tuong tu|gan giong|similar(?: to)?|resembles)\b")
_FONT_STYLE = re.compile(r"\b(?:monospace|don cach)\b")
_STYLE_APPEARANCE = re.compile(r"\b(?:trong nhu|nhin nhu|co ve|kieu|dang|resembles|looks like)\b")
_UNSUPPORTED_FONT_STYLE = re.compile(r"\b(?:font|phong chu)\s+(?:chu\s+)?ky thuat so\b")
_CLAUSE_BREAK = re.compile(r"[\n;!?]+|[,.](?=\s)|\b(?:nhung|but)\b")
_NEGATED = re.compile(r"\b(?:khong(?!\s+chan\b)|chua|tranh|not|without|avoid|don.t|thay vi|instead of)\b")
_PIXELS = {
    "720p": (1280, 720), "1080p": (1920, 1080), "1440p": (2560, 1440),
    "2160p": (3840, 2160), "4k": (3840, 2160), "8k": (7680, 4320),
}
VIDEO_PLAN_SCHEMA_NAME = "hustlytasker_video_task_plan_v2"
_CRITERIA_LIMIT = 4
_INVALID = ErrorCode.INVALID_PROVIDER_RESPONSE


def _normalized(text):
    decomposed = unicodedata.normalize("NFKD", text.casefold().replace("đ", "d"))
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _number(text):
    return Decimal(text.replace(",", "."))


def _specs(text):
    return {
        *(("fps", _number(before or after)) for before, after in _FPS.findall(text)),
        *(("duration", _number(value)) for value in _DURATION.findall(text)),
        *(("resolution", (int(width), int(height))) for width, height in _RESOLUTION.findall(text)),
        *(("resolution", _PIXELS[label]) for label in _RESOLUTION_LABEL.findall(text)),
        *(("container", container) for container in _CONTAINER.findall(text)),
        *(("plugin", name) for name in _PLUGIN.findall(text)),
        *(("software", name) for name in _SOFTWARE.findall(text)),
        *(("bitrate_kbps", _number(value) * (1000 if unit == "m" else 1))
          for value, unit in _BITRATE.findall(text)),
        *(("measurement", _number(value), {"pixel": "px", "pixels": "px"}.get(unit, unit))
          for value, unit in _MEASURE.findall(_RESOLUTION.sub("", text))),
    }


def _techniques(text):
    return {name for name, pattern in _TECHNIQUES.items() if pattern.search(text)}


def _affirmative(text):
    return " \n ".join(clause for clause in _CLAUSE_BREAK.split(text) if not _NEGATED.search(clause))


def _without_hex(text):
    if not _HEX.search(text):
        return text
    text = _COLOR_PREFIX.sub("", text)
    text = _HEX.sub("", text)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"\s+([,.!?])", r"\1", " ".join(text.split()))
    return text.strip(" ,.;:–—-")


def _unqualified_font_style(text):
    return any(not _STYLE_APPEARANCE.search(text[max(0, style.start() - 30):style.start()])
               for style in _FONT_STYLE.finditer(text))


@sensitive_variables()
def review_observation(observation):
    """Adapt saved rows and new one-frame findings without changing their refs."""
    description = observation["description"]
    category, certainty = observation["category"], observation["certainty"]
    if _HEX.search(description):
        description = _without_hex(description)
        if not description or _COLOR_STUB.fullmatch(_normalized(description)):
            return {**observation, "category": "VERIFY", "certainty": "UNKNOWN",
                    "description": "Chưa xác minh được mã màu từ khung hình."}
    normalized = _normalized(description)
    if category == "PRODUCTION" and certainty != "UNKNOWN":
        certainty = "INFERRED"
        if _FONT.search(normalized) and not _FONT_COMPARISON.search(normalized):
            description = f"Gợi ý font tương tự. {description}"
    elif (category == "VERIFY" or certainty == "UNKNOWN"
          or _techniques(normalized) or _specs(normalized)
          or _GEOMETRY.search(normalized) or _INTENT.search(normalized)
          or _FONT.search(normalized) or _EXACT_FONT.search(normalized)
          or _UNSUPPORTED_FONT_STYLE.search(normalized) or _unqualified_font_style(normalized)):
        category, certainty = "VERIFY", "UNKNOWN"
    if len(description) > 300:
        raise AIError(ErrorCode.INVALID_PROVIDER_RESPONSE)
    return {**observation, "category": category, "certainty": certainty, "description": description}


def is_observed(observation):
    return observation["certainty"] == "OBSERVED" and observation["category"] not in ("VERIFY", "PRODUCTION")


def is_suggestion(observation):
    return observation["category"] == "PRODUCTION" and observation["certainty"] != "UNKNOWN"


@sensitive_variables()
def review_draft(plan, *, frames, media, requirements, approved):
    """Fail closed on unsupported technical requirements in Task fields."""
    explicit = "\n".join((requirements, *(item["description"] for item in approved)))
    technical_source = _affirmative(_normalized(explicit))
    allowed_specs = _specs(technical_source)
    allowed_specs.update((
        ("duration", Decimal(media["duration_ms"]) / 1000),
        ("resolution", (media["width"], media["height"])),
        ("container", media["container"]),
    ))
    allowed_techniques = _techniques(technical_source)
    allowed_fonts = set(_FONT.findall(technical_source))
    manager_colors = set(_HEX.findall(_affirmative(_normalized(requirements))))
    for task in plan["tasks"]:
        mandatory = f'{task["title"]}\n{task["description"]}'
        # Only manager input grants permission through an affirmative clause.
        # A model can hide a claimed setting inside unrelated or compound
        # negation, so every term in its proposal prose must be authorized.
        normalized = _normalized(mandatory)
        color_codes = set(_HEX.findall(normalized))
        if (redact_provider_text(mandatory) != mandatory
                or not _specs(normalized) <= allowed_specs
                or not _techniques(normalized) <= allowed_techniques
                or not set(_GEOMETRY.findall(normalized)) <= set(_GEOMETRY.findall(technical_source))
                or not set(_INTENT.findall(normalized)) <= set(_INTENT.findall(technical_source))
                or not set(_FONT.findall(normalized)) <= allowed_fonts
                or not color_codes <= manager_colors
                or (color_codes and _MEASURED_COLOR.search(normalized))
                or not {ref.upper() for ref in _FRAME_REF.findall(mandatory)} <= frames):
            raise AIError(ErrorCode.INVALID_PROVIDER_RESPONSE, fields=("tasks",))
        for field, maximum in (("title", 255), ("description", 2000)):
            text = _HEX.sub(lambda match: f"{match[0]} (màu do quản lý yêu cầu)", task[field])
            task[field] = _text(text, field=field, maximum=maximum, code=_INVALID)
        if task["estimated_hours"] is not None:
            task["notes"] = "Số giờ là ước tính, cần quản lý duyệt."
    for field in ("assumptions", "warnings"):
        if field in plan:
            plan[field] = [clean for item in plan[field] if (clean := _without_hex(redact_provider_text(item)))]
    return plan


@sensitive_variables()
def _completion_sources(data):
    """Build criterion text exclusively from the redacted model input."""
    sources = {}
    for prefix, label, entries in (
        ("O", "Khớp với quan sát", ((item[2], item[3]) for item in data["observations"])),
        ("P", "Thực hiện gợi ý đã duyệt", data["approved"]),
    ):
        for index, (frames, description) in enumerate(entries, start=1):
            if description.strip() and REDACTED not in description:
                sources[f"{prefix}{index}"] = f"{label} {frames} «{' '.join(description.split())}»"
    requirements = data["requirements"]
    if requirements.strip() and REDACTED not in requirements:
        sources["MANAGER"] = f"Đáp ứng yêu cầu của quản lý «{' '.join(requirements.split())}»"
    media = data["media"]
    duration = format(Decimal(media["duration_ms"]) / 1000, "f").replace(".", ",")
    sources["MEDIA"] = f"Khớp thông số đã xác minh {media['container'].upper()} {media['width']}×{media['height']}, {duration} giây."
    return sources


@sensitive_variables()
def video_plan_schema(count, data):
    schema = _schema(count)
    task = schema["properties"]["tasks"]["items"]
    refs = list(_completion_sources(data))
    if not any(ref.startswith("O") for ref in refs):
        raise AIError(ErrorCode.VALIDATION_ERROR, fields=("observations",))
    task["properties"]["completion_refs"] = {"type": "array", "items": {"type": "string", "enum": refs}}
    task["required"].append("completion_refs")
    return schema


@sensitive_variables()
def parse_video_plan(raw, *, count, deadline, data, review=None):
    """Resolve model-selected criteria and keep the existing saved draft shape."""
    document = _strict_json(raw, LIMITS, parse_float=Decimal)
    _object(document, fields=("tasks", "assumptions", "warnings"), code=_INVALID, path="response")
    rows = _array(document["tasks"], field="tasks", minimum=count or 1, maximum=count or LIMITS.max_tasks, code=_INVALID)
    sources = _completion_sources(data)
    completion_criteria = []
    for row in rows:
        _object(row, fields=("title", "description", "priority", "estimated_hours", "completion_refs"),
                code=_INVALID, path="tasks")
        refs = [_enum(ref, sources, field="completion_refs", code=_INVALID) for ref in _array(
            row.pop("completion_refs"), field="completion_refs", minimum=1, maximum=_CRITERIA_LIMIT, code=_INVALID,
        )]
        if len(set(refs)) != len(refs) or not any(ref.startswith("O") for ref in refs):
            raise AIError(_INVALID, fields=("completion_refs",))
        row["description"] = _text(row["description"], field="description", maximum=2000, required=True, code=_INVALID).strip()
        completion_criteria.append("\n".join(f"- {sources[ref]}" for ref in refs))
    plan = _parse_live_plan_data(document, count=count, deadline=deadline)
    if review is not None:
        plan = review(plan)
    for task, criteria in zip(plan["tasks"], completion_criteria, strict=True):
        description = f"Phương án thực hiện đề xuất\n{task['description']}\n\nTiêu chí hoàn thành\n{criteria}"
        task["description"] = _text(description, field="description", maximum=2000, required=True, code=_INVALID)
    if len(json.dumps(plan, ensure_ascii=False).encode("utf-8")) > LIMITS.max_request_bytes - 1024:
        raise AIError(_INVALID, fields=("tasks",))
    return plan
