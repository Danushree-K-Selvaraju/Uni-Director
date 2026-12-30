# Uni Director - Assessment Model Tests

import unittest

from datetime import date

from models.assessment import Assessment

from core.marks_predictor import predict_marks


class TestAssessment(unittest.TestCase):

    def setUp(self):

        self.assessment = Assessment(
            course_id="sample-course-id",
            name="Periodical 1",
            maximum_marks=50,
            weightage=20
        )

    def test_create_assessment(self):

        self.assertEqual(
            self.assessment.name,
            "Periodical 1"
        )

    def test_generated_id(self):

        self.assertTrue(
            self.assessment.assessment_id
        )

    def test_default_status(self):

        self.assertEqual(
            self.assessment.status,
            "upcoming"
        )

    def test_empty_name(self):

        with self.assertRaises(ValueError):

            Assessment("sample-course-id", "")

    def test_negative_maximum_marks(self):

        with self.assertRaises(ValueError):

            Assessment(
                "sample-course-id",
                "Exam",
                maximum_marks=-50
            )

    def test_zero_maximum_marks(self):

        with self.assertRaises(ValueError):

            Assessment(
                "sample-course-id",
                "Exam",
                maximum_marks=0
            )

    def test_invalid_weightage(self):

        with self.assertRaises(ValueError):

            self.assessment.update_weightage(110)

    def test_zero_weightage(self):

        self.assessment.update_weightage(0)

        self.assertEqual(
            self.assessment.weightage,
            0
        )

    def test_unknown_weightage(self):

        self.assessment.update_weightage(None)

        self.assertIsNone(
            self.assessment.weightage
        )

    def test_record_marks(self):

        self.assessment.record_marks(42)

        self.assertEqual(
            self.assessment.obtained_marks,
            42
        )

        self.assertEqual(
            self.assessment.status,
            "graded"
        )

    def test_zero_obtained_marks(self):

        self.assessment.record_marks(0)

        self.assertEqual(
            self.assessment.obtained_marks,
            0
        )

        self.assertEqual(
            self.assessment.status,
            "graded"
        )

    def test_invalid_obtained_marks(self):

        with self.assertRaises(ValueError):

            self.assessment.record_marks(60)

    def test_negative_obtained_marks(self):

        with self.assertRaises(ValueError):

            self.assessment.record_marks(-5)

    def test_clear_marks(self):

        self.assessment.record_marks(42)

        self.assessment.clear_marks()

        self.assertIsNone(
            self.assessment.obtained_marks
        )

        self.assertEqual(
            self.assessment.status,
            "awaiting_results"
        )

    def test_calculate_percentage(self):

        self.assessment.record_marks(42)

        self.assertAlmostEqual(
            self.assessment.calculate_percentage(),
            84
        )

    def test_calculate_weighted_marks(self):

        self.assessment.record_marks(42)

        self.assertAlmostEqual(
            self.assessment.calculate_weighted_marks(),
            16.8
        )

    def test_pending_percentage(self):

        self.assertIsNone(
            self.assessment.calculate_percentage()
        )

    def test_pending_weighted_marks(self):

        self.assertIsNone(
            self.assessment.calculate_weighted_marks()
        )

    def test_update_maximum_marks(self):

        self.assessment.update_maximum_marks(100)

        self.assertEqual(
            self.assessment.maximum_marks,
            100
        )

    def test_invalid_maximum_marks_update(self):

        self.assessment.record_marks(42)

        with self.assertRaises(ValueError):

            self.assessment.update_maximum_marks(30)

    def test_update_scheduled_date(self):

        exam_date = date(2027, 1, 25)

        self.assessment.update_scheduled_date(
            exam_date
        )

        self.assertEqual(
            self.assessment.scheduled_date,
            exam_date
        )

    def test_invalid_date(self):

        with self.assertRaises(ValueError):

            self.assessment.update_scheduled_date(
                "2027-01-25"
            )

    def test_invalid_status(self):

        with self.assertRaises(ValueError):

            self.assessment.update_status("unknown")

    def test_graded_without_marks(self):

        with self.assertRaises(ValueError):

            self.assessment.update_status("graded")

    def test_cancelled_assessment(self):

        self.assessment.update_status("cancelled")

        with self.assertRaises(ValueError):

            self.assessment.record_marks(42)

    def test_prediction_dictionary(self):

        result = self.assessment.to_prediction_dict()

        self.assertEqual(
            result["maximum_marks"],
            50
        )

        self.assertEqual(
            result["weightage"],
            20
        )

        self.assertIsNone(
            result["obtained_marks"]
        )

    def test_unknown_maximum_marks(self):

        assessment = Assessment(
            "sample-course-id",
            "Quiz"
        )

        with self.assertRaises(ValueError):

            assessment.record_marks(10)

    def test_date_serialization(self):

        self.assessment.update_scheduled_date(
            date(2027, 1, 25)
        )

        result = self.assessment.to_dict()

        self.assertEqual(
            result["scheduled_date"],
            "2027-01-25"
        )

    def test_cancelled_prediction(self):

        self.assessment.update_status("cancelled")

        with self.assertRaises(ValueError):

            self.assessment.to_prediction_dict()

    def test_marks_predictor_integration(self):

        assessment1 = Assessment(
            "sample-course-id",
            "Internal Exam",
            maximum_marks=50,
            weightage=40,
            obtained_marks=40
        )

        assessment2 = Assessment(
            "sample-course-id",
            "Final Exam",
            maximum_marks=100,
            weightage=60
        )

        result = predict_marks(
            [
                assessment1.to_prediction_dict(),
                assessment2.to_prediction_dict()
            ],
            80
        )

        self.assertAlmostEqual(
            result["required_percentage"],
            80
        )

        self.assertEqual(
            result["status"],
            "Mathematically achievable"
        )


if __name__ == "__main__":
    unittest.main()