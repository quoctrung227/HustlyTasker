"""Bound video draft requirements to the reviewed evidence and manager input."""

import re
import unicodedata
from decimal import Decimal

from django.views.decorators.debug import sensitive_variables

from .errors import AIError, ErrorCode


_HEX = re.compile(r"#[\da-fA-F]{6}\b")
_APPROXIMATE = re.compile(r"\b(?:xap xi|gan dung|uoc luong|approx(?:imate(?:ly)?)?)\s*[:(]?\s*$")
_COLOR_EXACT = re.compile(r"\b(?:chinh xac|tuyet doi|exact(?:ly)?)\b")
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
_MOTION = r"(?:chuyen dong|di chuyen|dich chuyen|motion|movement|mov(?:e|ing)|animate|animation)"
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
    r"\b(arial|helvetica|consolas|monospace|times new roman|montserrat|roboto|verdana|calibri"
    r"|futura|gotham|inter|courier(?: new)?|poppins|open sans|ky thuat so|don cach)\b"
)
_EXACT_FONT = re.compile(r"\b(?:font|phong chu)\s+(?:ten|chinh xac)\b")
_FONT_COMPARISON = re.compile(r"\b(?:tuong tu|gan giong|similar(?: to)?|resembles)\b")
_CLAUSE_BREAK = re.compile(r"[\n;!?]+|[,.](?=\s)|\b(?:nhung|but)\b")
_NEGATED = re.compile(r"\b(?:khong(?!\s+chan\b)|chua|tranh|not|without|avoid|don.t|thay vi|instead of)\b")
_PIXELS = {
    "720p": (1280, 720), "1080p": (1920, 1080), "1440p": (2560, 1440),
    "2160p": (3840, 2160), "4k": (3840, 2160), "8k": (7680, 4320),
}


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
        *(("bitrate_kbps", _number(value) * (1000 if unit == "m" else 1))
          for value, unit in _BITRATE.findall(text)),
    }


def _techniques(text):
    return {name for name, pattern in _TECHNIQUES.items() if pattern.search(text)}


def _affirmative(text):
    return " \n ".join(clause for clause in _CLAUSE_BREAK.split(text) if not _NEGATED.search(clause))


def _qualify_colors(text, *, maximum, error, approved_colors=()):
    def qualify(match):
        color = match[0]
        before = _normalized(text[max(0, match.start() - 25):match.start()])
        if color.casefold() in approved_colors or _APPROXIMATE.search(before):
            return color
        return f"xấp xỉ {color}"

    qualified = _HEX.sub(qualify, text)
    if len(qualified) > maximum:
        raise AIError(error)
    return qualified


@sensitive_variables()
def review_observation(observation):
    """Adapt saved rows and new one-frame findings without changing their refs."""
    description = observation["description"]
    category, certainty = observation["category"], observation["certainty"]
    normalized = _normalized(description)
    if category == "PRODUCTION" and certainty != "UNKNOWN":
        certainty = "INFERRED"
        if _FONT.search(normalized) and not _FONT_COMPARISON.search(normalized):
            description = f"Gợi ý font tương tự. {description}"
    elif (category == "VERIFY" or certainty == "UNKNOWN"
          or _techniques(normalized) or _specs(normalized)
          or _FONT.search(normalized) or _EXACT_FONT.search(normalized)
          or (_HEX.search(description) and _COLOR_EXACT.search(normalized))):
        category, certainty = "VERIFY", "UNKNOWN"
    return {**observation, "category": category, "certainty": certainty,
            "description": _qualify_colors(
                description, maximum=300, error=ErrorCode.INVALID_PROVIDER_RESPONSE,
            )}


def is_observed(observation):
    return observation["certainty"] == "OBSERVED" and observation["category"] not in ("VERIFY", "PRODUCTION")


def is_suggestion(observation):
    return observation["category"] == "PRODUCTION" and observation["certainty"] != "UNKNOWN"


@sensitive_variables()
def review_draft(plan, *, frames, media, findings, requirements, approved):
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
    approved_colors = set(_HEX.findall(technical_source))
    allowed_colors = approved_colors | {
        match.casefold() for row in findings for match in _HEX.findall(row["description"])
    }
    for task in plan["tasks"]:
        mandatory = f'{task["title"]}\n{task["description"]}'
        normalized = _affirmative(_normalized(mandatory))
        color_codes = set(_HEX.findall(normalized))
        if (not _specs(normalized) <= allowed_specs
                or not _techniques(normalized) <= allowed_techniques
                or not set(_FONT.findall(normalized)) <= allowed_fonts
                or not color_codes <= allowed_colors
                or (color_codes - approved_colors and _COLOR_EXACT.search(normalized))
                or not {ref.upper() for ref in _FRAME_REF.findall(mandatory)} <= frames):
            raise AIError(ErrorCode.INVALID_PROVIDER_RESPONSE, fields=("tasks",))
        task["title"] = _qualify_colors(task["title"], maximum=255, error=ErrorCode.INVALID_PROVIDER_RESPONSE,
                                        approved_colors=approved_colors)
        task["description"] = _qualify_colors(task["description"], maximum=2000,
                                              error=ErrorCode.INVALID_PROVIDER_RESPONSE, approved_colors=approved_colors)
        if task["estimated_hours"] is not None:
            task["notes"] = "Số giờ là ước tính, cần quản lý duyệt."
    return plan
