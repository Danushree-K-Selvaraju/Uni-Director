# Uni Director - Shared Validation Tests

import unittest

from core.validators import (
    validate_number,
    validate_non_negative,
    validate_positive,
    validate_range,
    validate_percentage,
    validate_text,
    validate_non_empty_list,
    validate_positive_integer,
    validate_grade_points
)


class TestValidators(unittest.TestCase):

    def test_valid_number(self):
        self.assertEqual(validate_number(10, "Value"), 10)

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            validate_number("hello", "Value")

    def test_boolean_number(self):
        with self.assertRaises(ValueError):
            validate_number(True, "Value")

    def test_infinite_number(self):
        with self.assertRaises(ValueError):
            validate_number(float("inf"), "Value")

    def test_nan_number(self):
        with self.assertRaises(ValueError):
            validate_number(float("nan"), "Value")

    def test_non_negative_zero(self):
        self.assertEqual(validate_non_negative(0, "Credits"), 0)

    def test_negative_number(self):
        with self.assertRaises(ValueError):
            validate_non_negative(-5, "Credits")

    def test_positive_number(self):
        self.assertEqual(validate_positive(5, "Credits"), 5)

    def test_zero_positive_number(self):
        with self.assertRaises(ValueError):
            validate_positive(0, "Credits")

    def test_valid_range(self):
        self.assertEqual(validate_range(5, 0, 10, "Value"), 5)

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            validate_range(15, 0, 10, "Value")

    def test_valid_percentage(self):
        self.assertEqual(validate_percentage(85, "Marks"), 85)

    def test_invalid_percentage(self):
        with self.assertRaises(ValueError):
            validate_percentage(110, "Marks")

    def test_text_cleaning(self):
        self.assertEqual(
            validate_text("  Physics  ", "Subject"),
            "Physics"
        )

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            validate_text("   ", "Subject")

    def test_valid_list(self):
        self.assertEqual(
            validate_non_empty_list([1, 2], "Subjects"),
            [1, 2]
        )

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            validate_non_empty_list([], "Subjects")

    def test_positive_integer(self):
        self.assertEqual(
            validate_positive_integer(5, "Count"), 5
        )

    def test_fractional_integer(self):
        with self.assertRaises(ValueError):
            validate_positive_integer(2.5, "Count")

    def test_dynamic_grade_scale(self):
        self.assertEqual(validate_grade_points(3.8, 4), 3.8)

    def test_invalid_grade_points(self):
        with self.assertRaises(ValueError):
            validate_grade_points(11, 10)


if __name__ == "__main__":
    unittest.main()