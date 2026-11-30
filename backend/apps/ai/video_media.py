"""Process one bounded upload in short-lived, network-disabled decoder containers."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path
from uuid import uuid4

from django.conf import settings
from django.views.decorators.debug import sensitive_variables

from .errors import AIError, ErrorCode


_IMAGE_ID = re.compile(r"sha256:[0-9a-f]{64}\Z")
_CONTAINER_ID = re.compile(rb"[0-9a-f]{64}\Z")
_FRAME_TIME = re.compile(rb"^\[Parsed_showinfo_\d+ @ 0x[\da-f]+\] n:\s*0\s+pts:\s*-?\d+\s+pts_time:([-+\deE.]+)\b", re.MULTILINE)
_MAX_FRAME_BYTES = 512 * 1024
_MAX_AXIS = 1920
_MAX_PIXELS = 1920 * 1080
_PROCESS_SECONDS = 45
_CLEANUP_SECONDS = 4
_MEDIA_SLOTS = threading.BoundedSemaphore(2)
_ISO_BRANDS = {
    b"isom", b"iso2", b"iso3", b"iso4", b"iso5", b"iso6", b"iso7", b"iso8",
    b"iso9", b"mp41", b"mp42", b"avc1", b"dash", b"M4V ", b"MSNV", b"mp71",
}


@dataclass(frozen=True, slots=True)
class VideoFrame:
    ref: str
    timestamp_ms: int
    image: bytes = field(repr=False)
    mime_type: str = "image/jpeg"


@dataclass(frozen=True, slots=True)
class PreparedVideo:
    metadata: dict
    frames: tuple[VideoFrame, ...]


def _fail(code=ErrorCode.VIDEO_INVALID):
    raise AIError(code) from None


@dataclass(frozen=True, slots=True)
class _Engine:
    executable: Path
    image: str
    directory: Path

    @property
    def command(self):
        endpoint = "npipe:////./pipe/docker_engine" if os.name == "nt" else "unix:///var/run/docker.sock"
        return [str(self.executable), "--config", str(self.directory / "docker"), "--host", endpoint]

    @property
    def environment(self):
        # The CLI needs Windows loader paths. It does not need project env,
        # Docker context, credential helpers, proxy configuration or API keys.
        return {name: os.environ[name] for name in ("SYSTEMROOT", "WINDIR", "TEMP", "TMP") if name in os.environ}


def _engine(directory):
    image = getattr(settings, "AI_VIDEO_DECODER_IMAGE", "")
    executable = getattr(settings, "AI_VIDEO_DOCKER_PATH", "") or shutil.which("docker")
    if not executable or not isinstance(image, str) or not _IMAGE_ID.fullmatch(image):
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    executable = Path(executable)
    if not executable.is_absolute() or not executable.is_file() or executable.anchor.startswith("\\\\"):
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    return _Engine(executable, image, directory)


@sensitive_variables()
def _capture(engine, arguments, *, deadline, output_limit=8 * 1024, error_limit=64 * 1024):
    if time.monotonic() >= deadline:
        _fail(ErrorCode.VIDEO_PROCESSING_TIMEOUT)
    try:
        process = subprocess.Popen(
            [*engine.command, *arguments], cwd=engine.directory, env=engine.environment,
            shell=False, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
    except OSError:
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)

    buffers = bytearray(), bytearray()
    overflow = threading.Event()

    def drain(pipe, buffer, maximum):
        with pipe:
            for chunk in iter(lambda: pipe.read1(8192), b""):
                remaining = maximum - len(buffer)
                buffer.extend(chunk[:remaining])
                if len(chunk) > remaining:
                    overflow.set()
                    return

    readers = [threading.Thread(target=drain, args=(pipe, buffer, maximum), daemon=True)
               for pipe, buffer, maximum in zip((process.stdout, process.stderr), buffers,
                                                 (output_limit, error_limit), strict=True)]
    try:
        for reader in readers:
            reader.start()
        while process.poll() is None:
            if overflow.is_set():
                _fail()
            if time.monotonic() >= deadline:
                _fail(ErrorCode.VIDEO_PROCESSING_TIMEOUT)
            time.sleep(0.015)
        for reader in readers:
            reader.join(timeout=max(0, deadline - time.monotonic()))
        if any(reader.is_alive() for reader in readers):
            _fail(ErrorCode.VIDEO_PROCESSING_TIMEOUT)
        if overflow.is_set():
            _fail()
        return process.returncode, bytes(buffers[0]), bytes(buffers[1])
    finally:
        if process.poll() is None:
            process.kill()
        process.wait(timeout=2)
        for reader in readers:
            if reader.is_alive():
                reader.join(timeout=1)


def _image_present(engine):
    template = '{{.Id}} {{index .Config.Labels "org.hustlytasker.video-decoder"}}'
    status, output, _ = _capture(engine, ["image", "inspect", "--format", template, engine.image],
                                 deadline=time.monotonic() + 3)
    return status == 0 and output.strip() == f"{engine.image} 1".encode("ascii")


def media_ready():
    """Only an explicitly configured, already-local immutable decoder is usable."""
    try:
        with tempfile.TemporaryDirectory(prefix="ht-video-ready-") as directory:
            return _image_present(_engine(Path(directory)))
    except (AIError, OSError, subprocess.SubprocessError):
        return False


def _remove_owned_container(engine, name, label):
    deadline = time.monotonic() + _CLEANUP_SECONDS
    status, output, _ = _capture(engine, ["container", "ls", "--all", "--no-trunc", "--format", "{{.ID}}",
                                          "--filter", f"name=^/{name}$", "--filter", f"label={label}"],
                                 deadline=deadline)
    if status != 0:
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    identity = output.strip()
    if not identity:
        return
    if not _CONTAINER_ID.fullmatch(identity):
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    status, _, _ = _capture(engine, ["container", "rm", "--force", identity.decode("ascii")], deadline=deadline)
    if status != 0:
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)


@sensitive_variables()
def _decode(engine, source, executable, arguments, *, deadline, output_limit):
    if time.monotonic() >= deadline:
        _fail(ErrorCode.VIDEO_PROCESSING_TIMEOUT)
    nonce = uuid4().hex
    name = f"ht-video-{nonce}"
    label = f"org.hustlytasker.video-job={nonce}"
    # Keep Docker's mount-spec delimiters out of its structured argument.
    if any(char in str(source) for char in (",", "\r", "\n", '"')):
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    options = ["container", "create", "--name", name, "--label", label, "--pull=never",
               "--network", "none", "--read-only", "--user", "65534:65534", "--cap-drop", "ALL",
               "--security-opt", "no-new-privileges", "--cpus", "1", "--memory", "512m",
               "--memory-swap", "512m", "--pids-limit", "16", "--log-driver", "none",
               "--mount", f"type=bind,src={source},dst=/input/video,readonly",
               "--entrypoint", f"/usr/bin/{executable}", engine.image]
    try:
        # Complete this short daemon operation even when the decode budget is
        # about to expire. Killing a create client mid-ack leaves an ambiguous
        # container that may appear after the first cleanup lookup.
        status, output, _ = _capture(engine, [*options, *arguments], deadline=time.monotonic() + _CLEANUP_SECONDS)
        identity = output.strip()
        if status != 0 or not _CONTAINER_ID.fullmatch(identity):
            _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
        status, data, diagnostics = _capture(engine, ["container", "start", "--attach", identity.decode("ascii")],
                                             deadline=deadline, output_limit=output_limit)
        if status != 0:
            _fail()
        return data, diagnostics
    finally:
        _remove_owned_container(engine, name, label)


def _vint(data, offset, *, element=False):
    if offset >= len(data):
        _fail()
    lead = data[offset]
    length = 9 - lead.bit_length()
    if not 1 <= length <= (4 if element else 8) or offset + length > len(data):
        _fail()
    value = int.from_bytes(data[offset:offset + length], "big")
    if not element:
        maximum = (1 << (7 * length)) - 1
        value &= maximum
        if value == maximum:
            _fail()
    return value, offset + length


def _file_type(source):
    with source.open("rb") as file:
        head = file.read(4096)
    if head[:4] == b"\x1a\x45\xdf\xa3":
        size, offset = _vint(head, 4)
        end = offset + size
        if end > len(head):
            _fail()
        while offset < end:
            element, offset = _vint(head, offset, element=True)
            size, offset = _vint(head, offset)
            if offset + size > end:
                _fail()
            if element == 0x4282 and head[offset:offset + size] == b"webm":
                return "webm", "matroska"
            offset += size
        _fail()
    if len(head) >= 16 and head[4:8] == b"ftyp" and 16 <= int.from_bytes(head[:4], "big") <= source.stat().st_size:
        if head[8:12] == b"qt  ":
            return "mov", "mov"
        if head[8:12] in _ISO_BRANDS:
            return "mp4", "mov"
    _fail()


def _input_options(demuxer):
    options = ["-max_alloc", "134217728", "-protocol_whitelist", "file,pipe",
               "-probesize", "8388608", "-analyzeduration", "5000000", "-f", demuxer]
    if demuxer == "mov":
        options += ["-enable_drefs", "0", "-use_absolute_path", "0"]
    return options


def _seconds(value):
    if not isinstance(value, str) or len(value) > 32:
        _fail()
    try:
        result = Decimal(value)
    except InvalidOperation:
        _fail()
    if not result.is_finite() or result.adjusted() > 10:
        _fail()
    return result


@sensitive_variables()
def _probe(engine, source, container, demuxer, *, deadline, duration_limit):
    stdout, _ = _decode(engine, source, "ffprobe", [
        "-v", "error", *_input_options(demuxer), "-select_streams", "V:0", "-show_entries",
        "format=format_name,duration:stream=index,codec_name,width,height,duration", "-of", "json", "/input/video",
    ], deadline=deadline, output_limit=16 * 1024)
    try:
        probed = json.loads(stdout)
        video, = probed["streams"]
        details = probed["format"]
        index, width, height = (video[field] for field in ("index", "width", "height"))
        if (demuxer not in details["format_name"].split(",") or type(index) is not int or not 0 <= index < 64
                or type(width) is not int or type(height) is not int or not 0 < width <= _MAX_AXIS
                or not 0 < height <= _MAX_AXIS or width * height > _MAX_PIXELS
                or not video.get("codec_name")):
            _fail()
        duration = _seconds(details["duration"])
        stream_duration = video.get("duration")
        if stream_duration not in (None, "N/A"):
            duration = max(duration, _seconds(stream_duration))
    except (AttributeError, KeyError, ValueError, TypeError):
        _fail()
    if duration > duration_limit:
        _fail(ErrorCode.VIDEO_TOO_LONG)
    duration_ms = int(duration * 1000)
    if duration_ms < 1:
        _fail()
    return {"duration_ms": duration_ms, "width": width, "height": height, "container": container}, index


@sensitive_variables()
def _frame(engine, source, demuxer, index, target_ms, *, deadline, duration_ms):
    image, diagnostics = _decode(engine, source, "ffmpeg", [
        "-hide_banner", "-nostdin", "-loglevel", "info", "-xerror", "-copyts", "-start_at_zero",
        "-ss", f"{target_ms // 1000}.{target_ms % 1000:03d}", *_input_options(demuxer),
        "-threads", "1", "-i", "/input/video", "-map", f"0:{index}", "-map_metadata", "-1", "-map_chapters", "-1",
        "-an", "-sn", "-dn",
        "-filter_threads", "1", "-vf", "scale=768:768:force_original_aspect_ratio=decrease:force_divisible_by=2,showinfo",
        "-frames:v", "1", "-c:v", "mjpeg", "-threads:v", "1", "-q:v", "6", "-f", "image2pipe", "pipe:1",
    ], deadline=deadline, output_limit=_MAX_FRAME_BYTES)
    if not image:
        return None
    stamps = _FRAME_TIME.findall(diagnostics)
    if not image.startswith(b"\xff\xd8") or not image.endswith(b"\xff\xd9") or not stamps:
        _fail()
    # Input metadata precedes our filter. Use the actual filter event after it.
    timestamp_ms = int(_seconds(stamps[-1].decode("ascii")) * 1000)
    if not 0 <= timestamp_ms <= duration_ms:
        _fail()
    return timestamp_ms, image


@sensitive_variables()
def _prepare(upload, max_frames):
    size_limit = min(50, getattr(settings, "AI_VIDEO_MAX_SIZE_MB", 50)) * 1024 * 1024
    duration_limit = min(120, getattr(settings, "AI_VIDEO_MAX_DURATION_SECONDS", 120))
    frame_limit = min(3, getattr(settings, "AI_VIDEO_MAX_FRAMES", 1))
    if max_frames is not None:
        frame_limit = min(frame_limit, max_frames)
    if frame_limit < 1:
        _fail()
    if upload.size > size_limit:
        _fail(ErrorCode.VIDEO_TOO_LARGE)
    if not _MEDIA_SLOTS.acquire(blocking=False):
        _fail(ErrorCode.RATE_LIMITED)
    try:
        with tempfile.TemporaryDirectory(prefix="ht-video-") as directory:
            directory = Path(directory)
            engine = _engine(directory)
            if not _image_present(engine):
                _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
            source = directory / "video"
            copied = 0
            with source.open("xb") as file:
                for chunk in upload.chunks(chunk_size=64 * 1024):
                    copied += len(chunk)
                    if copied > size_limit:
                        _fail(ErrorCode.VIDEO_TOO_LARGE)
                    file.write(chunk)
            # The enclosing host directory remains private; the unprivileged
            # decoder receives only this one file as a read-only mount.
            source.chmod(0o644)
            container, demuxer = _file_type(source)
            deadline = time.monotonic() + _PROCESS_SECONDS
            metadata, stream_index = _probe(engine, source, container, demuxer, deadline=deadline,
                                            duration_limit=duration_limit)
            duration = metadata["duration_ms"]
            # Sample opening/middle/late sections without assuming frame rate
            # or treating the requested seek as the decoded frame's timestamp.
            targets = ((0,), (0, duration * 4 // 5), (0, duration // 2, duration * 4 // 5))[frame_limit - 1]
            frames = {}
            for target in targets:
                result = _frame(engine, source, demuxer, stream_index, target, deadline=deadline, duration_ms=duration)
                if result is not None:
                    timestamp, image = result
                    frames.setdefault(timestamp, image)
            if not frames:
                _fail()
            return PreparedVideo(metadata, tuple(VideoFrame(f"F{order}", timestamp, image)
                                                  for order, (timestamp, image) in enumerate(sorted(frames.items()), 1)))
    except (OSError, subprocess.SubprocessError):
        _fail(ErrorCode.VIDEO_DECODER_UNAVAILABLE)
    finally:
        _MEDIA_SLOTS.release()


@contextmanager
def prepare_video(upload, *, max_frames=None):
    # Capture only bounded images in memory. Host files and decoder containers
    # have already been removed before the caller can dispatch to Groq.
    yield _prepare(upload, max_frames)
