"""Deterministic provider wire envelopes for the owned browser test server."""

import json
from contextlib import contextmanager
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace

from apps.ai.contracts import ISSUE_CATEGORIES
from apps.ai.groq_adapter import GROQ_CHAT_URL, GROQ_MODEL, GroqTransportResponse
from apps.ai.openai_adapter import TransportResponse


VIDEO_FRAME_TIMES = {"F1": 0, "F2": 3000, "F3": 4800}
VIDEO_REPLAY_PATH = Path(__file__).resolve().parents[1] / "backend/apps/ai/testdata/groq_video_multiframe_replay.json"
EMPTY_FIRST_FRAME = VIDEO_REPLAY_PATH.with_name("groq_video_empty_first_frame.json")


class BrowserFakeTransport:
    offline = False

    def __init__(self, _key):
        pass

    def post(self, *, url, body, timeout_seconds, max_response_bytes, control):
        control.check()
        request = json.loads(body)
        data = json.loads(request["input"][1]["content"][0]["text"])
        name = request["text"]["format"]["name"]
        output = _synthetic_output(name, data)
        return TransportResponse(200, json.dumps({
            "object": "response", "status": "completed", "model": request["model"],
            "output": [{"type": "message", "role": "assistant", "status": "completed",
                        "content": [{"type": "output_text", "text": json.dumps(output)}]}],
            "usage": {"input_tokens": 150, "output_tokens": 75, "total_tokens": 225},
        }).encode())


def unexpected_ai_transport(self, **kwargs):
    raise AssertionError("An unselected provider cannot be used by the isolated browser runner.")


def groq_browser_post(self, *, url, body, timeout_seconds, max_response_bytes, control):
    control.check()
    request = json.loads(body)
    response_schema = request["response_format"]
    if (url != GROQ_CHAT_URL or request["model"] != GROQ_MODEL
            or request["stream"] or request["include_reasoning"] or "tools" in request
            or response_schema["type"] != "json_schema" or response_schema["json_schema"]["strict"] is not True):
        raise AssertionError("Unexpected isolated Groq wire contract.")
    data = json.loads(request["messages"][1]["content"])
    output = _synthetic_output(response_schema["json_schema"]["name"], data)
    return GroqTransportResponse(200, json.dumps({
        "object": "chat.completion", "model": request["model"],
        "choices": [{"index": 0, "finish_reason": "stop",
                     "message": {"role": "assistant", "content": json.dumps(output)}}],
        "usage": {"prompt_tokens": 150, "completion_tokens": 75, "total_tokens": 225,
                  "completion_tokens_details": {"reasoning_tokens": 25}},
    }).encode())


@contextmanager
def browser_fake_decode(upload, *, max_frames=None):
    from apps.ai.video_media import PreparedVideo, VideoFrame

    marker = upload.read(64)
    if max_frames is None or max_frames < 1:
        raise AssertionError("Expected an explicit synthetic video upload and capacity.")
    jpeg = b"\xff\xd8\xff\xd9"
    if marker == b"synthetic-video-decoder-marker":
        yield PreparedVideo({"duration_ms": 4000, "width": 160, "height": 90, "container": "mp4"},
                            (VideoFrame("F1", 1250, jpeg),))
    elif marker == b"synthetic-video-no-evidence":
        yield PreparedVideo({"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
                            (VideoFrame("F1", 0, jpeg),))
    elif marker == b"synthetic-video-partial-replay":
        # The real upload normally selects one frame at 6000 TPM. Only this
        # fixture expands selection, with an elapsed-window simulation below.
        yield PreparedVideo({"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
                            tuple(VideoFrame(ref, ms, jpeg) for ref, ms in VIDEO_FRAME_TIMES.items()))
    else:
        raise AssertionError("Unexpected isolated video marker.")


def install_video_browser_transport():
    from django.conf import settings
    from django.utils import timezone

    from apps.ai import governance, live_runtime, video_media

    if settings.SETTINGS_MODULE != "config.test_settings":
        raise RuntimeError("Video fakes require owned test settings.")
    elapsed = timedelta()

    def simulated_now():
        return timezone.now() + elapsed

    def fake_post(transport, **kwargs):
        nonlocal elapsed
        response = groq_video_browser_post(transport, **kwargs)
        # Each fake response finishes one logical minute apart. Governance
        # still reserves and settles the real quota for every fake request.
        elapsed += timedelta(seconds=61)
        return response

    settings.AI_VIDEO_ENABLED = True
    video_media.media_ready = lambda: True
    video_media.prepare_video = browser_fake_decode
    governance.timezone = SimpleNamespace(now=simulated_now)
    live_runtime.GroqHttpsTransport.post = fake_post


def groq_video_browser_post(self, *, url, body, timeout_seconds, max_response_bytes, control):
    from apps.ai.video_vision import VISION_MODEL

    control.check()
    request = json.loads(body)
    schema = request["response_format"]["json_schema"]
    if url != GROQ_CHAT_URL or schema["strict"] is not True or request["stream"] or "tools" in request:
        raise AssertionError("Unexpected isolated video request contract.")
    user_content = request["messages"][1]["content"]
    if request["model"] == VISION_MODEL and schema["name"] == "hustlytasker_video_frame_v1":
        index, image = user_content
        if image != {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,/9j/2Q=="}}:
            raise AssertionError("Unexpected synthetic frame.")
        frame = json.loads(index["text"])
        if frame == {"frame_id": "F1", "timestamp_ms": 1250}:
            output = {**frame, "observations": [
                {"category": "GRAPHICS", "certainty": "OBSERVED", "description": "Logo nằm góc phải."},
                {"category": "PRODUCTION", "certainty": "INFERRED", "description": "Có thể thêm gạch nhấn vàng."},
                {"category": "OVERVIEW", "certainty": "OBSERVED", "description": "Nền đang chuyển động dọc."},
            ]}
            input_tokens, output_tokens = 2248, 80
        elif frame == {"frame_id": "F1", "timestamp_ms": 0}:
            output = json.loads(EMPTY_FIRST_FRAME.read_text(encoding="utf-8"))
            input_tokens, output_tokens = 886, 21
        elif frame == {"frame_id": "F3", "timestamp_ms": 4800}:
            output = {**frame, "observations": [{"category": "GRAPHICS", "certainty": "OBSERVED",
                                                "description": "Hình vuông viền ngọc lam bên phải."}]}
            input_tokens, output_tokens = 908, 84
        else:
            output = json.loads(VIDEO_REPLAY_PATH.read_text(encoding="utf-8"))[frame["frame_id"]]
            if output["timestamp_ms"] != frame["timestamp_ms"]:
                raise AssertionError("Unexpected recorded frame timestamp.")
            output["observations"].append({"category": "VERIFY", "certainty": "UNKNOWN", "description": ""})
            input_tokens, output_tokens = 883, 169
    elif request["model"] == GROQ_MODEL and schema["name"] == "hustlytasker_video_task_plan_v2":
        data = json.loads(user_content)
        source_frame = "F3" if data["media"]["duration_ms"] == 6000 else "F1"
        frames = set(data["frames"])
        if frames != {source_frame} or not data["observations"]:
            raise AssertionError("Synthesis requires verified frame references and reviewed content.")
        if source_frame == "F3" and (data["observations"] != [
                ["GRAPHICS", "OBSERVED", "F3", "Hình vuông viền ngọc lam bên phải."]
        ] or data["approved"]):
            raise AssertionError("The partial result only uses the reviewed F3 outline.")
        if any("chuyển động dọc" in item[3] for item in data["observations"]):
            raise AssertionError("An uncertain motion claim entered the required observations.")
        output = {"tasks": [{"title": f"Công việc kiểm thử video {index + 1}",
                            "description": f"Chuẩn bị đồ họa theo khung hình {source_frame}.",
                            "priority": "MEDIUM", "estimated_hours": 2,
                            "completion_refs": ["O1"] + (["P1"] if data["approved"] else [])}
                           for index in range(data["count"] or 1)], "assumptions": [], "warnings": []}
        input_tokens, output_tokens = 210, 80
    else:
        return groq_browser_post(self, url=url, body=body, timeout_seconds=timeout_seconds,
                                 max_response_bytes=max_response_bytes, control=control)
    return GroqTransportResponse(200, json.dumps({
        "object": "chat.completion", "model": request["model"],
        "choices": [{"index": 0, "finish_reason": "stop", "message": {
            "role": "assistant", "content": json.dumps(output),
        }}],
        "usage": {"prompt_tokens": input_tokens, "completion_tokens": output_tokens,
                  "total_tokens": input_tokens + output_tokens},
    }).encode())


def _synthetic_output(name, data):
    if name == "hustlytasker_live_task_plan_v1":
        return {
            "tasks": [{"title": f"Công việc kiểm thử AI {i + 1}",
                       "description": "Mô tả kiểm thử từ transport giả.",
                       "priority": "MEDIUM", "estimated_hours": 2}
                      for i in range(data["task_count"] or 2)],
            "assumptions": [], "warnings": [],
        }
    if name != "hustlytasker_feedback_v2":
        raise RuntimeError("Unexpected isolated AI schema.")
    source = data["sources"][0]
    return {
        "contract_version": "ai.feedback.v2", "summary": "Tóm tắt kiểm thử AI",
        "issues": [{"category": ISSUE_CATEGORIES[0], "description": "Kiểm tra nguồn phản hồi.",
                    "severity": "MEDIUM", "source_refs": [source["ref"]],
                    "evidence": [{"source_ref": source["ref"], "quote": source["text"][:80].strip()}]}],
        "suggested_actions": [{"action": "Kiểm tra lại phản hồi", "priority": "MEDIUM",
                               "rationale": "", "source_refs": [source["ref"]]}],
        "uncertainty": "", "warnings": [],
    }
