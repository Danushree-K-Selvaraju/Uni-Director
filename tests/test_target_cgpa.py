# Uni Director - Target CGPA Tests

import unittest

from core.target_cgpa import calculate_required_gpa


class TestTargetCGPA(unittest.TestCase):

    def test_achievable_target(self):

        result = calculate_required_gpa(
            8.5, 40, 120, 9.2, 10
        )

        self.assertAlmostEqual(
            result["required_gpa"],
            9.433333333333334
        )

        self.assertEqual(
            result["status"],
            "Mathematically achievable"
        )

    def test_maximum_achievable_cgpa(self):

        result = calculate_required_gpa(
            8.5, 40, 120, 9.2, 10
        )

        self.assertAlmostEqual(
            result["maximum_achievable_cgpa"],
            9.625
        )

    def test_impossible_target(self):

        result = calculate_required_gpa(
            8.5, 40, 120, 9.9, 10
        )

        self.assertEqual(
            result["status"],
            "Mathematically impossible"
        )

    def test_maximum_gpa_required(self):

        result = calculate_required_gpa(
            8, 40, 40, 9, 10
        )

        self.assertAlmostEqual(result["required_gpa"], 10)

        self.assertEqual(
            result["status"],
            "Maximum GPA required"
        )

    def test_target_already_secured(self):

        result = calculate_required_gpa(
            10, 80, 20, 7, 10
        )

        self.assertEqual(result["required_gpa"], 0)

        self.assertEqual(
            result["status"],
            "Target already secured"
        )

    def test_new_student(self):

        result = calculate_required_gpa(
            0, 0, 160, 9.2, 10
        )

        self.assertAlmostEqual(result["required_gpa"], 9.2)

    def test_four_point_scale(self):

        result = calculate_required_gpa(
            3.5, 40, 40, 3.7, 4
        )

        self.assertAlmostEqual(result["required_gpa"], 3.9)

    def test_invalid_current_cgpa(self):

        with self.assertRaises(ValueError):
            calculate_required_gpa(11, 40, 120, 9, 10)

    def test_invalid_target(self):

        with self.assertRaises(ValueError):
            calculate_required_gpa(8, 40, 120, 11, 10)

    def test_zero_remaining_credits(self):

        with self.assertRaises(ValueError):
            calculate_required_gpa(8, 40, 0, 9, 10)

    def test_negative_completed_credits(self):

        with self.assertRaises(ValueError):
            calculate_required_gpa(8, -40, 120, 9, 10)

    def test_invalid_new_student(self):

        with self.assertRaises(ValueError):
            calculate_required_gpa(8, 0, 120, 9, 10)


if __name__ == "__main__":
    unittest.main()