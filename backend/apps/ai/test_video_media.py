import json
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase, override_settings

from . import video_media as media
from .errors import AIError, ErrorCode


_MP4 = b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x01isommp42"
_WEBM = b"\x1a\x45\xdf\xa3\x87\x42\x82\x84webm"
_JPEG = b"\xff\xd8synthetic-jpeg\xff\xd9"
_ID = b"a" * 64
_SHOWINFO = b"[Parsed_showinfo_1 @ 0x123ab] n:   0 pts: 100 pts_time:"


def metadata(*, duration="4.000000", width=160, height=120):
    return json.dumps({"format": {"format_name": "mov,mp4,m4a,3gp,3g2,mj2", "duration": duration},
                       "streams": [{"codec_name": "h264", "index": 0, "width": width, "height": height}]}).encode()


@override_settings(AI_VIDEO_MAX_FRAMES=3, AI_VIDEO_MAX_SIZE_MB=1, AI_VIDEO_MAX_DURATION_SECONDS=4)
class VideoMediaTests(SimpleTestCase):
    def prepare(self, content=_MP4, *, responses=None, max_frames=None):
        upload = SimpleUploadedFile("untrusted-but-valid-extension.mp4", content, "video/mp4")
        with patch.object(media, "_engine", return_value=object()), patch.object(media, "_image_present", return_value=True), \
                patch.object(media, "_decode", side_effect=responses) as decoder:
            self.decoder = decoder
            with media.prepare_video(upload, max_frames=max_frames) as prepared:
                for call in decoder.call_args_list:
                    self.assertFalse(call.args[1].exists())
                    self.assertEqual(call.args[1].name, "video")
                return prepared

    def test_uses_decoder_timestamps_and_cleans_the_temporary_upload(self):
        result = self.prepare(responses=[(metadata(), b""),
                                         (_JPEG, b"Input metadata n:0 pts:10 pts_time:55\n" + _SHOWINFO + b"0.1 fmt:yuvj420p"),
                                         (_JPEG, _SHOWINFO + b"2.1 fmt:yuvj420p"),
                                         (_JPEG, _SHOWINFO + b"3.5 fmt:yuvj420p")])
        self.assertEqual(result.metadata, {"duration_ms": 4000, "width": 160, "height": 120, "container": "mp4"})
        self.assertEqual([(item.ref, item.timestamp_ms) for item in result.frames], [("F1", 100), ("F2", 2100), ("F3", 3500)])
        for frame in result.frames:
            self.assertEqual(frame.mime_type, "image/jpeg")
            self.assertNotIn("synthetic-jpeg", repr(frame))
        for call in self.decoder.call_args_list:
            self.assertIn("file,pipe", call.args[3])
            self.assertTrue({"-enable_drefs", "-use_absolute_path"}.issubset(call.args[3]))
            self.assertNotIn("untrusted-but-valid-extension.mp4", str(call.args[3]))

    def test_samples_only_the_governance_capacity(self):
        result = self.prepare(max_frames=1, responses=[(metadata(), b""),
                                                        (_JPEG, _SHOWINFO + b"0 fmt:yuvj420p")])
        self.assertEqual(len(result.frames), 1)
        self.assertEqual(self.decoder.call_count, 2)

    def test_rejects_unclear_or_invalid_container_before_decode(self):
        for content in (b"not an mp4", _WEBM.replace(b"webm", b"mkv!"), _MP4.replace(b"isom", b"heic")):
            with self.subTest(content=content), self.assertRaises(AIError) as error:
                self.prepare(content)
            self.assertEqual(error.exception.code, ErrorCode.VIDEO_INVALID)
            self.decoder.assert_not_called()

    def test_accepts_webm_and_mov_signatures_before_probe_validation(self):
        for content, output in ((_WEBM, ("webm", "matroska")), (_MP4.replace(b"isom", b"qt  "), ("mov", "mov"))):
            with self.subTest(container=output[0]), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "video"
                path.write_bytes(content)
                self.assertEqual(media._file_type(path), output)

    def test_rejects_the_upload_limit_before_decoder_access(self):
        with self.assertRaises(AIError) as error:
            self.prepare(_MP4 + b"x" * (1024 * 1024))
        self.assertEqual(error.exception.code, ErrorCode.VIDEO_TOO_LARGE)
        self.decoder.assert_not_called()

    def test_rejects_duration_and_pixel_limit_and_cleans_temporary_upload(self):
        for invalid, code in ((metadata(duration="4.001"), ErrorCode.VIDEO_TOO_LONG),
                              (metadata(width=1920, height=1920), ErrorCode.VIDEO_INVALID)):
            with self.subTest(code=code), self.assertRaises(AIError) as error:
                self.prepare(responses=[(invalid, b"")])
            self.assertEqual(error.exception.code, code)
            self.assertFalse(self.decoder.call_args.args[1].exists())

    def test_failed_decoder_leaves_no_host_file_and_releases_processing_slot(self):
        failures = (ErrorCode.VIDEO_INVALID, ErrorCode.VIDEO_PROCESSING_TIMEOUT)
        for code in failures:
            with self.subTest(code=code), self.assertRaises(AIError) as error:
                self.prepare(responses=[AIError(code)])
            self.assertEqual(error.exception.code, code)
            self.assertFalse(self.decoder.call_args.args[1].exists())
        self.test_samples_only_the_governance_capacity()

    def test_decoder_config_limits_access_and_exact_owned_cleanup_on_timeout(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            source = path / "video"
            engine = media._Engine(path / "docker", "sha256:" + "a" * 64, path)
            with patch.object(media, "_capture", side_effect=[(0, _ID, b""), AIError(ErrorCode.VIDEO_PROCESSING_TIMEOUT),
                                                            (0, _ID, b""), (0, _ID, b"")]) as capture:
                with self.assertRaises(AIError) as error:
                    media._decode(engine, source, "ffprobe", ["/input/video"], deadline=time.monotonic() + 1, output_limit=100)
            self.assertEqual(error.exception.code, ErrorCode.VIDEO_PROCESSING_TIMEOUT)
            create, start, listing, remove = [call.args[1] for call in capture.call_args_list]
            self.assertTrue({"--pull=never", "--read-only", "--cpus", "--memory", "--pids-limit", "--log-driver",
                             "no-new-privileges", "65534:65534", "none", "ALL"}.issubset(create))
            self.assertEqual(create[create.index("--network") + 1], "none")
            self.assertEqual(create[create.index("--mount") + 1], f"type=bind,src={source},dst=/input/video,readonly")
            name = create[create.index("--name") + 1]
            label = create[create.index("--label") + 1]
            self.assertIn(f"name=^/{name}$", listing)
            self.assertIn(f"label={label}", listing)
            self.assertEqual(start, ["container", "start", "--attach", _ID.decode()])
            self.assertEqual(remove, ["container", "rm", "--force", _ID.decode()])
