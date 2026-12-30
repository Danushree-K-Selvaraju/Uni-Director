# Uni Director - Semester GPA Tests

import unittest

from core.cgpa_calculator import calculate_gpa


class TestGPA(unittest.TestCase):

    def test_normal_gpa(self):

        subjects = [
            {"credits": 4, "grade_points": 10},
            {"credits": 3, "grade_points": 9},
            {"credits": 3, "grade_points": 8}
        ]

        result = calculate_gpa(subjects)

        self.assertAlmostEqual(result["gpa"], 9.1)
        self.assertEqual(result["total_credits"], 10)
        self.assertEqual(result["total_credit_points"], 91)

    def test_single_subject(self):

        subjects = [
            {"credits": 4, "grade_points": 8}
        ]

        result = calculate_gpa(subjects)

        self.assertAlmostEqual(result["gpa"], 8)

    def test_zero_credit_subject(self):

        subjects = [
            {"credits": 4, "grade_points": 9},
            {"credits": 0, "grade_points": 10}
        ]

        result = calculate_gpa(subjects)

        self.assertAlmostEqual(result["gpa"], 9)

    def test_failed_subject(self):

        subjects = [
            {"credits": 4, "grade_points": 0}
        ]

        result = calculate_gpa(subjects)

        self.assertEqual(result["gpa"], 0)

    def test_empty_subjects(self):

        with self.assertRaises(ValueError):
            calculate_gpa([])

    def test_negative_credits(self):

        subjects = [
            {"credits": -3, "grade_points": 9}
        ]

        with self.assertRaises(ValueError):
            calculate_gpa(subjects)

    def test_negative_grade_points(self):

        subjects = [
            {"credits": 3, "grade_points": -2}
        ]

        with self.assertRaises(ValueError):
            calculate_gpa(subjects)

    def test_zero_total_credits(self):

        subjects = [
            {"credits": 0, "grade_points": 9}
        ]

        with self.assertRaises(ValueError):
            calculate_gpa(subjects)


if __name__ == "__main__":
    unittest.main()