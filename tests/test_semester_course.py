# Uni Director - Semester and Course Tests

import unittest

from models.semester import Semester
from models.course import Course

from core.grade_system import create_grade_system


class TestSemester(unittest.TestCase):

    def setUp(self):

        self.semester = Semester(
            profile_id="sample-profile-id",
            semester_number=2
        )

    def test_create_semester(self):

        self.assertEqual(
            self.semester.semester_number, 2
        )

    def test_generated_id(self):

        self.assertTrue(self.semester.semester_id)

    def test_default_status(self):

        self.assertEqual(
            self.semester.status, "upcoming"
        )

    def test_invalid_semester_number(self):

        with self.assertRaises(ValueError):

            Semester("sample-profile-id", 0)

    def test_invalid_status(self):

        with self.assertRaises(ValueError):

            self.semester.update_status("unknown")

    def test_update_status(self):

        self.semester.update_status("in_progress")

        self.assertEqual(
            self.semester.status, "in_progress"
        )

    def test_record_gpa(self):

        self.semester.record_gpa(9.2, 10)

        self.assertEqual(
            self.semester.reported_gpa, 9.2
        )

    def test_invalid_gpa(self):

        with self.assertRaises(ValueError):

            self.semester.record_gpa(11, 10)

    def test_unknown_gpa(self):

        self.assertIsNone(
            self.semester.reported_gpa
        )

    def test_dictionary_conversion(self):

        self.assertEqual(
            self.semester.to_dict()["semester_number"],
            2
        )


class TestCourse(unittest.TestCase):

    def setUp(self):

        self.course = Course(
            semester_id="sample-semester-id",
            course_name="Engineering Physics",
            credits=4
        )

        self.grade_system = create_grade_system(
            "Sample University",
            "2026",
            10,
            [
                {"letter": "O", "points": 10},
                {"letter": "A+", "points": 9},
                {"letter": "A", "points": 8},
                {"letter": "F", "points": 0}
            ]
        )

    def test_create_course(self):

        self.assertEqual(
            self.course.course_name,
            "Engineering Physics"
        )

    def test_generated_course_id(self):

        self.assertTrue(self.course.course_id)

    def test_empty_course_name(self):

        with self.assertRaises(ValueError):

            Course("sample-semester-id", "")

    def test_negative_credits(self):

        with self.assertRaises(ValueError):

            Course(
                "sample-semester-id",
                "Physics",
                credits=-4
            )

    def test_zero_credits(self):

        self.course.update_credits(0)

        self.assertEqual(self.course.credits, 0)

    def test_unknown_credits(self):

        self.course.update_credits(None)

        self.assertIsNone(self.course.credits)

    def test_update_credits(self):

        self.course.update_credits(3)

        self.assertEqual(self.course.credits, 3)

    def test_record_letter_grade(self):

        self.course.record_letter_grade(
            "A+",
            self.grade_system
        )

        self.assertEqual(self.course.letter_grade, "A+")

        self.assertEqual(self.course.grade_points, 9)

    def test_invalid_letter_grade(self):

        with self.assertRaises(ValueError):

            self.course.record_letter_grade(
                "Z",
                self.grade_system
            )

    def test_record_numerical_grade(self):

        self.course.record_grade_points(8, 10)

        self.assertEqual(self.course.grade_points, 8)

    def test_invalid_numerical_grade(self):

        with self.assertRaises(ValueError):

            self.course.record_grade_points(11, 10)

    def test_clear_grade(self):

        self.course.record_letter_grade(
            "O",
            self.grade_system
        )

        self.course.clear_grade()

        self.assertIsNone(self.course.letter_grade)

        self.assertIsNone(self.course.grade_points)

    def test_update_status(self):

        self.course.update_status("completed")

        self.assertEqual(
            self.course.status,
            "completed"
        )

    def test_invalid_status(self):

        with self.assertRaises(ValueError):

            self.course.update_status("unknown")

    def test_unknown_gpa_inclusion(self):

        self.assertIsNone(self.course.include_in_gpa)

    def test_exclude_from_gpa(self):

        self.course.update_gpa_inclusion(False)

        self.assertFalse(self.course.include_in_gpa)

    def test_include_in_gpa(self):

        self.course.update_gpa_inclusion(True)

        self.assertTrue(self.course.include_in_gpa)

    def test_invalid_gpa_inclusion(self):

        with self.assertRaises(ValueError):

            self.course.update_gpa_inclusion("yes")

    def test_dictionary_conversion(self):

        self.assertEqual(
            self.course.to_dict()["credits"],
            4
        )

    def test_numerical_grade_clears_letter(self):

        self.course.record_letter_grade(
            "O",
            self.grade_system
        )

        self.course.record_grade_points(8, 10)

        self.assertIsNone(self.course.letter_grade)

        self.assertEqual(self.course.grade_points, 8)


if __name__ == "__main__":
    unittest.main()