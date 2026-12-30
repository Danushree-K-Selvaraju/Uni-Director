# Uni Director - Grading and Assessment Validator Tests

import unittest

from models.university import University
from models.programme import Programme
from models.academic_profile import AcademicProfile
from models.course import Course
from models.assessment import Assessment
from models.grading_system import GradingSystem

from core.grading_assessment_validator import (
    validate_grading_system_relationship,
    validate_profile_grading_system,
    validate_course_grade,
    validate_assessment_relationship,
    analyse_assessment_structure,
    prepare_prediction_data,
    validate_grading_assessment_structure
)

from core.marks_predictor import predict_marks


class TestGradingAssessmentValidator(unittest.TestCase):

    def setUp(self):

        self.university = University(
            "Sample University",
            "India"
        )

        self.programme = Programme(
            university_id=self.university.university_id,
            degree="B.Tech",
            specialization="CSE",
            regulation="2026",
            total_semesters=8
        )

        self.profile = AcademicProfile(
            student_id="sample-student-id",
            programme_id=self.programme.programme_id,
            admission_year=2026,
            current_semester=2,
            maximum_grade_point=10
        )

        self.grading_system = GradingSystem(
            university_id=self.university.university_id,
            university_name=self.university.name,
            programme_id=self.programme.programme_id,
            regulation="2026",
            maximum_grade_point=10,
            grades=[
                {"letter": "O", "points": 10},
                {"letter": "A+", "points": 9},
                {"letter": "A", "points": 8},
                {"letter": "F", "points": 0}
            ]
        )

        self.course = Course(
            semester_id="sample-semester-id",
            course_name="Engineering Physics",
            course_code="PHY101",
            credits=4
        )

        self.assessment1 = Assessment(
            course_id=self.course.course_id,
            name="Internal Examination",
            maximum_marks=50,
            weightage=40,
            obtained_marks=40
        )

        self.assessment2 = Assessment(
            course_id=self.course.course_id,
            name="End Semester",
            maximum_marks=100,
            weightage=60
        )

        self.assessments = [
            self.assessment1,
            self.assessment2
        ]

        self.university_lookup = {
            self.university.university_id:
            self.university
        }

        self.programme_lookup = {
            self.programme.programme_id:
            self.programme
        }

        self.course_lookup = {
            self.course.course_id:
            self.course
        }

    def validate_grading(self):

        return validate_grading_system_relationship(
            self.grading_system,
            self.university_lookup,
            self.programme_lookup
        )

    def validate_compatibility(self):

        return validate_profile_grading_system(
            self.profile,
            self.programme,
            self.grading_system
        )

    def analyse(self):

        return analyse_assessment_structure(
            self.course,
            self.assessments
        )

    def test_valid_grading_relationship(self):

        self.assertTrue(self.validate_grading())

    def test_missing_university(self):

        self.grading_system.university_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate_grading()

    def test_university_name_mismatch(self):

        self.grading_system.university_name = "Other University"

        with self.assertRaises(ValueError):

            self.validate_grading()

    def test_missing_programme(self):

        self.grading_system.programme_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate_grading()

    def test_regulation_mismatch(self):

        self.grading_system.regulation = "2024"

        with self.assertRaises(ValueError):

            self.validate_grading()

    def test_university_wide_grading(self):

        self.grading_system.programme_id = None

        self.assertTrue(self.validate_grading())

        self.assertTrue(self.validate_compatibility())

    def test_valid_profile_compatibility(self):

        self.assertTrue(self.validate_compatibility())

    def test_profile_programme_mismatch(self):

        self.profile.programme_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate_compatibility()

    def test_grading_scale_mismatch(self):

        self.profile.maximum_grade_point = 4

        with self.assertRaises(ValueError):

            self.validate_compatibility()

    def test_profile_regulation_mismatch(self):

        self.grading_system.regulation = "2025"

        with self.assertRaises(ValueError):

            self.validate_compatibility()

    def test_valid_letter_grade(self):

        self.course.record_letter_grade(
            "A+",
            self.grading_system.to_engine_dict()
        )

        self.assertTrue(
            validate_course_grade(
                self.course,
                self.grading_system
            )
        )

    def test_invalid_letter_grade(self):

        self.course.letter_grade = "UNKNOWN"

        self.course.grade_points = 5

        with self.assertRaises(ValueError):

            validate_course_grade(
                self.course,
                self.grading_system
            )

    def test_letter_grade_points_mismatch(self):

        self.course.letter_grade = "A+"

        self.course.grade_points = 8

        with self.assertRaises(ValueError):

            validate_course_grade(
                self.course,
                self.grading_system
            )

    def test_missing_grade_points(self):

        self.course.letter_grade = "A+"

        with self.assertRaises(ValueError):

            validate_course_grade(
                self.course,
                self.grading_system
            )

    def test_grade_points_exceed_scale(self):

        self.course.grade_points = 11

        with self.assertRaises(ValueError):

            validate_course_grade(
                self.course,
                self.grading_system
            )

    def test_valid_assessment_relationship(self):

        self.assertTrue(
            validate_assessment_relationship(
                self.assessment1,
                self.course_lookup
            )
        )

    def test_missing_assessment_course(self):

        self.assessment1.course_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.analyse()

    def test_duplicate_assessment_id(self):

        self.assessments.append(self.assessment1)

        with self.assertRaises(ValueError):

            self.analyse()

    def test_complete_weightage(self):

        self.assertTrue(
            self.analyse()["weightage_complete"]
        )

    def test_prediction_ready(self):

        self.assertTrue(
            self.analyse()["prediction_ready"]
        )

    def test_excessive_weightage(self):

        self.assessment2.update_weightage(80)

        with self.assertRaises(ValueError):

            self.analyse()

    def test_incomplete_weightage(self):

        self.assessment2.update_weightage(40)

        self.assertFalse(
            self.analyse()["prediction_ready"]
        )

    def test_unknown_weightage(self):

        self.assessment2.update_weightage(None)

        self.assertEqual(
            self.analyse()["unknown_weightage_count"],
            1
        )

    def test_unknown_maximum_marks(self):

        self.assessment2.maximum_marks = None

        self.assertFalse(
            self.analyse()["prediction_ready"]
        )

    def test_cancelled_assessment(self):

        self.assessment2.update_status("cancelled")

        result = self.analyse()

        self.assertEqual(
            result["cancelled_count"],
            1
        )

        self.assertFalse(
            result["prediction_ready"]
        )

    def test_awaiting_results(self):

        self.assessment2.update_status(
            "awaiting_results"
        )

        self.assertFalse(
            self.analyse()["prediction_ready"]
        )

    def test_empty_assessments(self):

        self.assessments = []

        self.assertFalse(
            self.analyse()["prediction_ready"]
        )

    def test_invalid_obtained_marks(self):

        self.assessment1.obtained_marks = 60

        with self.assertRaises(ValueError):

            self.analyse()

    def test_graded_without_marks(self):

        self.assessment2.status = "graded"

        with self.assertRaises(ValueError):

            self.analyse()

    def test_prepare_prediction_data(self):

        data = prepare_prediction_data(
            self.course,
            self.assessments
        )

        self.assertEqual(len(data), 2)

    def test_block_incomplete_prediction(self):

        self.assessment2.update_weightage(None)

        with self.assertRaises(ValueError):

            prepare_prediction_data(
                self.course,
                self.assessments
            )

    def test_marks_predictor_integration(self):

        data = prepare_prediction_data(
            self.course,
            self.assessments
        )

        result = predict_marks(
            data,
            target_percentage=80
        )

        self.assertAlmostEqual(
            result["required_percentage"],
            80
        )

    def test_overall_validation(self):

        result = validate_grading_assessment_structure(
            [self.university],
            [self.programme],
            [self.grading_system],
            [self.course],
            self.assessments
        )

        self.assertTrue(result["is_valid"])

        self.assertEqual(
            result["prediction_ready_courses"],
            1
        )

    def test_four_point_scale(self):

        self.grading_system.update_configuration(
            4,
            [
                {"letter": "A", "points": 4},
                {"letter": "B", "points": 3},
                {"letter": "F", "points": 0}
            ]
        )

        self.profile.maximum_grade_point = 4

        self.assertTrue(
            self.validate_compatibility()
        )

    def test_zero_weightage_allowed(self):

        extra = Assessment(
            course_id=self.course.course_id,
            name="Practice Quiz",
            maximum_marks=10,
            weightage=0
        )

        self.assessments.append(extra)

        self.assertTrue(
            self.analyse()["prediction_ready"]
        )


if __name__ == "__main__":

    unittest.main()