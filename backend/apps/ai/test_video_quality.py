"""Video-only requirements must match the specificity of approved evidence."""

import json

from django.test import SimpleTestCase

from .errors import AIError, ErrorCode
from .video_quality import parse_video_plan, review_draft, review_observation, video_plan_schema


class VideoTechnicalRequirementsTests(SimpleTestCase):
    def review(self, output, manager):
        return review_draft(
            {"tasks": [{"title": "Dựng video", "description": output, "estimated_hours": None}]},
            frames={"F1"}, media={"duration_ms": 6000, "width": 640, "height": 360, "container": "mp4"},
            requirements=manager, approved=[],
        )

    def test_generic_permission_does_not_authorize_a_specific_plugin_or_rate(self):
        for output, manager in (
            ("Dùng plugin Twixtor.", "Dùng plugin nếu cần."),
            ("Dùng plugin Sapphire.", "Dùng plugin Twixtor."),
            ("Xuất bitrate 8 Mbps.", "Điều chỉnh bitrate."),
            ("Xuất bitrate 8 Mbps.", "Đặt bitrate 4 Mbps."),
            ("Dựng bằng After Effects.", "Dựng bằng CapCut."),
            ("Giữ lề 12 px.", "Giữ lề sao cho dễ đọc."),
            ("Đặt hình vuông cách đều các cạnh.", "Đặt hình vuông ở bên phải."),
            ("Tạo nền hoạt họa.", "Tạo nền đỏ."),
        ):
            with (self.subTest(output=output, manager=manager), self.assertRaises(AIError) as caught):
                self.review(output, manager)
            self.assertEqual(caught.exception.code, ErrorCode.INVALID_PROVIDER_RESPONSE)

    def test_matching_plugin_and_equivalent_bitrate_units_are_allowed(self):
        output = "Dùng plugin Twixtor. Giữ bitrate 4500 kbps."
        result = self.review(output, "Dùng plugin Twixtor. Giữ bitrate 4,5 Mbps.")
        self.assertEqual(result["tasks"][0]["description"], output)

    def test_verified_resolution_and_approved_spacing_remain_valid(self):
        output = "Xuất MP4 640×360 px. Giữ lề 12 pixel."
        result = self.review(output, "Giữ lề 12 px.")
        self.assertEqual(result["tasks"][0]["description"], output)

    def test_unrelated_negation_cannot_hide_unsupported_output_claim(self):
        for output in ("Dựng 60 FPS không rung.", "Không dùng 24 fps và xuất 60 fps."):
            with self.subTest(output=output), self.assertRaises(AIError):
                self.review(output, "Không dùng 60 fps. Xuất 24 fps.")

    def test_visible_type_and_position_stay_separate_from_measurement_and_intent(self):
        for description in ("Chữ trắng đậm, tiêu đề lớn hơn phụ đề.", "Hình vuông sáng ở góc phải.",
                            "Tiêu đề trông như chữ đơn cách."):
            self.assertEqual(review_observation({"description": description, "category": "GRAPHICS",
                                                 "certainty": "OBSERVED"})["certainty"], "OBSERVED")
        scenarios = ("Hình vuông cách đều các cạnh.", "Kích thước chữ 22 pt.", "Chữ trắng nhằm thu hút người xem.",
                     "Chữ dùng Consolas.", "Chữ trông giống Consolas.", "Dựng bằng Adobe Premiere Pro.")
        for description in scenarios:
            with self.subTest(description=description):
                observed = review_observation({"description": description, "category": "GRAPHICS", "certainty": "OBSERVED"})
                self.assertEqual((observed["category"], observed["certainty"]), ("VERIFY", "UNKNOWN"))

    def test_vision_cannot_claim_guessed_color_codes_and_keeps_visible_color_words(self):
        finding = {"category": "PALETTE", "certainty": "OBSERVED", "frame_ids": ["F1"]}
        observed = review_observation({**finding, "description": "Viền màu xanh teal (xấp xỉ #14665C)."})
        self.assertEqual(observed["description"], "Viền màu xanh teal")
        self.assertEqual(observed["certainty"], "OBSERVED")
        for description in ("#f43", "Nền dùng màu chính xác #ff4321.", "Màu nền #ccf03abb"):
            with self.subTest(description=description):
                result = review_observation({**finding, "description": description})
                self.assertEqual((result["category"], result["certainty"]), ("VERIFY", "UNKNOWN"))
                self.assertNotIn("#", result["description"])

    def test_only_manager_hex_can_be_a_draft_instruction(self):
        with self.assertRaises(AIError):
            self.review("Dùng nền #123456.", "Dùng nền tối.")
        with self.assertRaises(AIError):
            self.review("Dùng màu đo được từ khung #123456.", "Dùng nền #123456.")
        result = self.review("Dùng nền #123456.", "Dùng nền #123456.")
        self.assertIn("#123456 (màu do quản lý yêu cầu)", result["tasks"][0]["description"])


class VideoCompletionCriteriaTests(SimpleTestCase):
    data = {
        "observations": [["GRAPHICS", "OBSERVED", "F1", "Hình vuông bên phải."]],
        "approved": [["F1", "Thêm vạch vàng."]],
        "requirements": "Chèn phụ đề.",
        "media": {"duration_ms": 3250, "width": 640, "height": 360, "container": "mp4"},
    }

    def output(self, refs, **edits):
        return json.dumps({"tasks": [{"title": "Dựng intro", "description": "Dựng đồ họa cho intro.",
                                      "priority": "MEDIUM", "estimated_hours": 3.25, "completion_refs": refs, **edits}],
                           "assumptions": [], "warnings": []})

    def test_provider_refs_resolve_to_server_text_and_date(self):
        task_schema = video_plan_schema(1, self.data)["properties"]["tasks"]["items"]
        self.assertIn("completion_refs", task_schema["required"])
        self.assertEqual(task_schema["properties"]["completion_refs"]["items"]["enum"], ["O1", "P1", "MANAGER", "MEDIA"])
        deadline = "2026-12-20T03:30:00Z"
        plan = parse_video_plan(self.output(["O1", "P1", "MANAGER", "MEDIA"]), count=1, deadline=deadline, data=self.data)
        task = plan["tasks"][0]
        self.assertNotIn("completion_refs", task)
        self.assertEqual(task["proposed_deadline"], deadline)
        self.assertEqual(task["estimated_hours"], 3.25)
        self.assertTrue(task["description"].startswith("Phương án thực hiện đề xuất\n"))
        self.assertIn("Khớp với quan sát F1 «Hình vuông bên phải.»", task["description"])
        self.assertIn("Thực hiện gợi ý đã duyệt F1 «Thêm vạch vàng.»", task["description"])
        self.assertIn("Đáp ứng yêu cầu của quản lý «Chèn phụ đề.»", task["description"])
        self.assertIn("MP4 640×360, 3,25 giây", task["description"])

    def test_literal_manager_prohibition_is_safe_as_a_rendered_criterion(self):
        data = {**self.data, "requirements": "Không dùng 60 fps."}

        def review(plan):
            return review_draft(plan, frames={"F1"}, media=data["media"],
                                requirements=data["requirements"], approved=[])

        plan = parse_video_plan(self.output(["O1", "MANAGER"]), count=1, deadline=None, data=data, review=review)
        self.assertIn("Đáp ứng yêu cầu của quản lý «Không dùng 60 fps.»", plan["tasks"][0]["description"])

    def test_missing_unapproved_duplicate_or_non_observation_refs_fail_closed(self):
        for refs in ([], ["O2"], ["O1", "P2"], ["O1", "O1"], ["P1", "MANAGER", "MEDIA"]):
            with self.subTest(refs=refs), self.assertRaises(AIError) as caught:
                parse_video_plan(self.output(refs), count=1, deadline=None, data=self.data)
            self.assertEqual(caught.exception.code, ErrorCode.INVALID_PROVIDER_RESPONSE)

    def test_redacted_sources_and_absent_manager_input_cannot_become_criteria(self):
        data = {**self.data, "approved": [["F1", "[redacted]"]], "requirements": ""}
        schema = video_plan_schema(1, data)["properties"]["tasks"]["items"]
        self.assertEqual(schema["properties"]["completion_refs"]["items"]["enum"], ["O1", "MEDIA"])
        for ref in ("P1", "MANAGER"):
            with self.subTest(ref=ref), self.assertRaises(AIError):
                parse_video_plan(self.output(["O1", ref]), count=1, deadline=None, data=data)

    def test_description_and_manager_deadline_cannot_be_omitted_or_replaced_by_model(self):
        for output in (self.output(["O1"], description=""), self.output(["O1"], deadline="2026-12-20")):
            with self.assertRaises(AIError):
                parse_video_plan(output, count=1, deadline=None, data=self.data)
