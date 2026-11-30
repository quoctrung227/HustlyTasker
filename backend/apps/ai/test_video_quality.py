"""Video-only requirements must match the specificity of approved evidence."""

from django.test import SimpleTestCase

from .errors import AIError, ErrorCode
from .video_quality import review_draft


class VideoTechnicalRequirementsTests(SimpleTestCase):
    def review(self, output, manager):
        return review_draft(
            {"tasks": [{"title": "Dựng video", "description": output, "estimated_hours": None}]},
            frames={"F1"}, media={"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
            findings=[], requirements=manager, approved=[],
        )

    def test_generic_permission_does_not_authorize_a_specific_plugin_or_rate(self):
        for output, manager in (
            ("Dùng plugin Twixtor.", "Dùng plugin nếu cần."),
            ("Dùng plugin Sapphire.", "Dùng plugin Twixtor."),
            ("Xuất bitrate 8 Mbps.", "Điều chỉnh bitrate."),
            ("Xuất bitrate 8 Mbps.", "Đặt bitrate 4 Mbps."),
        ):
            with (self.subTest(output=output, manager=manager), self.assertRaises(AIError) as caught):
                self.review(output, manager)
            self.assertEqual(caught.exception.code, ErrorCode.INVALID_PROVIDER_RESPONSE)

    def test_matching_plugin_and_equivalent_bitrate_units_are_allowed(self):
        output = "Dùng plugin Twixtor. Giữ bitrate 4500 kbps."
        result = self.review(output, "Dùng plugin Twixtor. Giữ bitrate 4,5 Mbps.")
        self.assertEqual(result["tasks"][0]["description"], output)
