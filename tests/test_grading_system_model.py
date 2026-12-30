# Uni Director - Grading Configuration Model Tests

import unittest

from models.grading_system import GradingSystem
from models.course import Course


class TestGradingSystem(unittest.TestCase):

    def setUp(self):

        self.grading_system = GradingSystem(
            university_id="sample-university-id",
            university_name="Sample University",
            regulation="2026",
            maximum_grade_point=10,
            grades=[
                {"letter": "O", "points": 10},
                {"letter": "A+", "points": 9},
                {"letter": "A", "points": 8},
                {"letter": "F", "points": 0}
            ]
        )

    def test_create_grading_system(self):

        self.assertEqual(
            self.grading_system.maximum_grade_point,
            10
        )

    def test_generated_id(self):

        self.assertTrue(
            self.grading_system.grading_system_id
        )

    def test_default_verification_status(self):

        self.assertFalse(
            self.grading_system.is_verified
        )

    def test_optional_programme(self):

        self.assertIsNone(
            self.grading_system.programme_id
        )

    def test_invalid_university_id(self):

        with self.assertRaises(ValueError):

            GradingSystem(
                "",
                "Sample University",
                "2026",
                10,
                [{"letter": "O", "points": 10}]
            )

    def test_invalid_maximum_grade_point(self):

        with self.assertRaises(ValueError):

            GradingSystem(
                "uni-1",
                "Sample University",
                "2026",
                0,
                [{"letter": "O", "points": 10}]
            )

    def test_duplicate_grades(self):

        with self.assertRaises(ValueError):

            GradingSystem(
                "uni-1",
                "Sample University",
                "2026",
                10,
                [
                    {"letter": "A", "points": 10},
                    {"letter": "A", "points": 9}
                ]
            )

    def test_invalid_grade_points(self):

        with self.assertRaises(ValueError):

            GradingSystem(
                "uni-1",
                "Sample University",
                "2026",
                10,
                [{"letter": "A", "points": 11}]
            )

    def test_convert_grade(self):

        self.assertEqual(
            self.grading_system.convert_grade("A+"),
            9
        )

    def test_lowercase_grade_conversion(self):

        self.assertEqual(
            self.grading_system.convert_grade("a+"),
            9
        )

    def test_unknown_grade(self):

        with self.assertRaises(ValueError):

            self.grading_system.convert_grade("Z")

    def test_available_grades(self):

        self.assertEqual(
            self.grading_system.available_grades(),
            ["O", "A+", "A", "F"]
        )

    def test_engine_dictionary(self):

        result = self.grading_system.to_engine_dict()

        self.assertEqual(
            result["grades"]["O"],
            10
        )

    def test_update_configuration(self):

        self.grading_system.update_configuration(
            4,
            [
                {"letter": "A", "points": 4},
                {"letter": "B", "points": 3},
                {"letter": "F", "points": 0}
            ]
        )

        self.assertEqual(
            self.grading_system.maximum_grade_point,
            4
        )

        self.assertEqual(
            self.grading_system.convert_grade("A"),
            4
        )

    def test_invalid_update_preserves_configuration(self):

        with self.assertRaises(ValueError):

            self.grading_system.update_configuration(
                4,
                [{"letter": "A", "points": 10}]
            )

        self.assertEqual(
            self.grading_system.maximum_grade_point,
            10
        )

        self.assertEqual(
            self.grading_system.convert_grade("O"),
            10
        )

    def test_update_source_reference(self):

        self.grading_system.update_source_reference(
            "Sample regulation document"
        )

        self.assertEqual(
            self.grading_system.source_reference,
            "Sample regulation document"
        )

    def test_mark_verified(self):

        self.grading_system.update_source_reference(
            "Sample regulation document"
        )

        self.grading_system.mark_verified()

        self.assertTrue(
            self.grading_system.is_verified
        )

    def test_verification_without_source(self):

        with self.assertRaises(ValueError):

            self.grading_system.mark_verified()

    def test_mark_unverified(self):

        self.grading_system.update_source_reference(
            "Sample regulation document"
        )

        self.grading_system.mark_verified()

        self.grading_system.mark_unverified()

        self.assertFalse(
            self.grading_system.is_verified
        )

    def test_update_resets_verification(self):

        self.grading_system.update_source_reference(
            "Sample regulation document"
        )

        self.grading_system.mark_verified()

        self.grading_system.update_configuration(
            4,
            [{"letter": "A", "points": 4}]
        )

        self.assertFalse(
            self.grading_system.is_verified
        )

    def test_dictionary_conversion(self):

        result = self.grading_system.to_dict()

        self.assertEqual(
            result["maximum_grade_point"],
            10
        )

    def test_dictionary_copy_safety(self):

        result = self.grading_system.to_dict()

        result["grades"][0]["points"] = 5

        self.assertEqual(
            self.grading_system.convert_grade("O"),
            10
        )

    def test_four_point_scale(self):

        grading_system = GradingSystem(
            university_id="uni-2",
            university_name="Another University",
            regulation="2027",
            maximum_grade_point=4,
            grades=[
                {"letter": "A", "points": 4},
                {"letter": "B", "points": 3},
                {"letter": "F", "points": 0}
            ]
        )

        self.assertEqual(
            grading_system.convert_grade("A"),
            4
        )

    def test_course_integration(self):

        course = Course(
            semester_id="sample-semester-id",
            course_name="Physics",
            credits=4
        )

        course.record_letter_grade(
            "A+",
            self.grading_system.to_engine_dict()
        )

        self.assertEqual(
            course.grade_points,
            9
        )

    def test_source_change_resets_verification(self):

        self.grading_system.update_source_reference(
            "Document 1"
        )

        self.grading_system.mark_verified()

        self.grading_system.update_source_reference(
            "Document 2"
        )

        self.assertFalse(
            self.grading_system.is_verified
        )


if __name__ == "__main__":
    unittest.main()