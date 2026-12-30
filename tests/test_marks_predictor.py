# Uni Director - Marks Prediction Tests

import unittest

from core.marks_predictor import predict_marks


class TestMarksPredictor(unittest.TestCase):

    def setUp(self):

        self.assessments = [
            {
                "name": "Periodical 1",
                "maximum_marks": 50,
                "weightage": 20,
                "obtained_marks": 42
            },
            {
                "name": "Periodical 2",
                "maximum_marks": 50,
                "weightage": 20,
                "obtained_marks": 45
            },
            {
                "name": "Assignment",
                "maximum_marks": 20,
                "weightage": 10,
                "obtained_marks": 18
            },
            {
                "name": "End Semester",
                "maximum_marks": 100,
                "weightage": 50,
                "obtained_marks": None
            }
        ]

    def test_achievable_target(self):

        result = predict_marks(self.assessments, 90)

        self.assertAlmostEqual(
            result["required_percentage"], 92.4
        )

        self.assertEqual(
            result["status"],
            "Mathematically achievable"
        )

    def test_earned_weighted_marks(self):

        result = predict_marks(self.assessments, 90)

        self.assertAlmostEqual(
            result["earned_weighted_marks"], 43.8
        )

    def test_maximum_achievable_percentage(self):

        result = predict_marks(self.assessments, 90)

        self.assertAlmostEqual(
            result["maximum_achievable_percentage"], 93.8
        )

    def test_assessment_target(self):

        result = predict_marks(self.assessments, 90)

        self.assertAlmostEqual(
            result["assessment_targets"][0]["required_marks"],
            92.4
        )

    def test_impossible_target(self):

        result = predict_marks(self.assessments, 95)

        self.assertEqual(
            result["status"],
            "Mathematically impossible"
        )

        self.assertIsNone(result["required_percentage"])

    def test_target_already_secured(self):

        result = predict_marks(self.assessments, 40)

        self.assertEqual(result["required_percentage"], 0)

        self.assertEqual(
            result["status"],
            "Target already secured"
        )

    def test_invalid_target_percentage(self):

        with self.assertRaises(ValueError):
            predict_marks(self.assessments, 110)

    def test_empty_assessments(self):

        with self.assertRaises(ValueError):
            predict_marks([], 90)

    def test_invalid_total_weightage(self):

        self.assessments[0]["weightage"] = 10

        with self.assertRaises(ValueError):
            predict_marks(self.assessments, 90)

    def test_invalid_obtained_marks(self):

        self.assessments[0]["obtained_marks"] = 60

        with self.assertRaises(ValueError):
            predict_marks(self.assessments, 90)

    def test_invalid_maximum_marks(self):

        self.assessments[0]["maximum_marks"] = 0

        with self.assertRaises(ValueError):
            predict_marks(self.assessments, 90)

    def test_all_assessments_completed(self):

        self.assessments[3]["obtained_marks"] = 80

        result = predict_marks(self.assessments, 90)

        self.assertEqual(result["remaining_weightage"], 0)

        self.assertEqual(
            result["status"],
            "Mathematically impossible"
        )


if __name__ == "__main__":
    unittest.main()
    