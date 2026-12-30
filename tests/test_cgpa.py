# Uni Director - Cumulative CGPA Tests

import unittest

from core.cumulative_cgpa import calculate_cgpa


class TestCGPA(unittest.TestCase):

    def test_normal_cgpa(self):

        semesters = [
            {"gpa": 9.2, "credits": 20},
            {"gpa": 8.8, "credits": 22}
        ]

        result = calculate_cgpa(semesters)

        self.assertAlmostEqual(
            result["cgpa"],
            377.6 / 42
        )

        self.assertEqual(result["total_credits"], 42)

        self.assertEqual(result["total_semesters"], 2)

    def test_single_semester(self):

        semesters = [
            {"gpa": 8.5, "credits": 22}
        ]

        result = calculate_cgpa(semesters)

        self.assertAlmostEqual(result["cgpa"], 8.5)

    def test_equal_credit_semesters(self):

        semesters = [
            {"gpa": 8, "credits": 20},
            {"gpa": 10, "credits": 20}
        ]

        result = calculate_cgpa(semesters)

        self.assertAlmostEqual(result["cgpa"], 9)

    def test_empty_semesters(self):

        with self.assertRaises(ValueError):
            calculate_cgpa([])

    def test_negative_gpa(self):

        semesters = [
            {"gpa": -2, "credits": 20}
        ]

        with self.assertRaises(ValueError):
            calculate_cgpa(semesters)

    def test_zero_credits(self):

        semesters = [
            {"gpa": 9, "credits": 0}
        ]

        with self.assertRaises(ValueError):
            calculate_cgpa(semesters)

    def test_negative_credits(self):

        semesters = [
            {"gpa": 9, "credits": -20}
        ]

        with self.assertRaises(ValueError):
            calculate_cgpa(semesters)


if __name__ == "__main__":
    unittest.main()