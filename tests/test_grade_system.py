# Uni Director - Grading System Tests

import unittest

from core.grade_system import (
    create_grade_system,
    get_grade_points,
    get_available_grades
)


class TestGradeSystem(unittest.TestCase):

    def setUp(self):

        self.grades = [
            {"letter": "O", "points": 10},
            {"letter": "A+", "points": 9},
            {"letter": "A", "points": 8},
            {"letter": "F", "points": 0}
        ]

        self.grade_system = create_grade_system(
            "Sample University",
            "2026",
            10,
            self.grades
        )

    def test_create_grade_system(self):

        self.assertEqual(
            self.grade_system["university_name"],
            "Sample University"
        )

        self.assertEqual(
            self.grade_system["maximum_grade_point"], 10
        )

    def test_grade_conversion(self):

        points = get_grade_points("A+", self.grade_system)

        self.assertEqual(points, 9)

    def test_lowercase_grade(self):

        points = get_grade_points("a+", self.grade_system)

        self.assertEqual(points, 9)

    def test_grade_with_spaces(self):

        points = get_grade_points("  A+  ", self.grade_system)

        self.assertEqual(points, 9)

    def test_available_grades(self):

        self.assertEqual(
            get_available_grades(self.grade_system),
            ["O", "A+", "A", "F"]
        )

    def test_unknown_grade(self):

        with self.assertRaises(ValueError):
            get_grade_points("Z", self.grade_system)

    def test_duplicate_grade(self):

        self.grades.append({"letter": "O", "points": 9})

        with self.assertRaises(ValueError):
            create_grade_system(
                "Sample University", "2026", 10, self.grades
            )

    def test_invalid_grade_points(self):

        self.grades[0]["points"] = 11

        with self.assertRaises(ValueError):
            create_grade_system(
                "Sample University", "2026", 10, self.grades
            )

    def test_empty_university_name(self):

        with self.assertRaises(ValueError):
            create_grade_system(
                "", "2026", 10, self.grades
            )

    def test_empty_grade_list(self):

        with self.assertRaises(ValueError):
            create_grade_system(
                "Sample University", "2026", 10, []
            )

    def test_missing_maximum_grade(self):

        self.grades[0]["points"] = 9

        with self.assertRaises(ValueError):
            create_grade_system(
                "Sample University", "2026", 10, self.grades
            )

    def test_four_point_grading_scale(self):

        grades = [
            {"letter": "A", "points": 4},
            {"letter": "B", "points": 3},
            {"letter": "C", "points": 2},
            {"letter": "F", "points": 0}
        ]

        system = create_grade_system(
            "Another University",
            "2026",
            4,
            grades
        )

        self.assertEqual(get_grade_points("A", system), 4)


if __name__ == "__main__":
    unittest.main()