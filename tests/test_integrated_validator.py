# Uni Director - Integrated Validator Tests

import unittest

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.grading_system import GradingSystem
from models.assessment import Assessment
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic

from core.integrated_validator import (
    select_grading_system,
    resolve_profile_grading_systems,
    validate_complete_academic_data
)


class TestIntegratedValidator(unittest.TestCase):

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

        self.student = Student("Sample Student")

        self.profile = AcademicProfile(
            student_id=self.student.student_id,
            programme_id=self.programme.programme_id,
            admission_year=2026,
            current_semester=1,
            maximum_grade_point=10
        )

        self.semester = Semester(
            profile_id=self.profile.profile_id,
            semester_number=1,
            status="in_progress"
        )

        self.course = Course(
            semester_id=self.semester.semester_id,
            course_name="Python Programming",
            credits=4,
            status="completed",
            include_in_gpa=True,
            grade_points=9
        )

        self.grading = GradingSystem(
            university_id=self.university.university_id,
            university_name=self.university.name,
            programme_id=self.programme.programme_id,
            regulation="2026",
            maximum_grade_point=10,
            grades=[
                {"letter": "O", "points": 10},
                {"letter": "A+", "points": 9},
                {"letter": "F", "points": 0}
            ],
            source_reference="Sample Regulation"
        )

        self.grading.mark_verified()

        self.dataset = {
            "universities": [self.university],
            "programmes": [self.programme],
            "students": [self.student],
            "profiles": [self.profile],
            "semesters": [self.semester],
            "courses": [self.course],
            "grading_systems": [self.grading],
            "assessments": [],
            "documents": [],
            "units": [],
            "topics": [],
            "outcomes": []
        }

    def validate(self):

        return validate_complete_academic_data(
            **self.dataset
        )

    def readiness(self):

        return self.validate()["profile_summaries"][0]

    def test_valid_dataset(self):

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_profile_count(self):

        self.assertEqual(
            self.validate()["total_profiles"],
            1
        )

    def test_programme_specific_grading(self):

        selected = select_grading_system(
            self.programme,
            [self.grading]
        )

        self.assertEqual(selected, self.grading)

    def test_university_wide_grading(self):

        self.grading.programme_id = None

        selected = select_grading_system(
            self.programme,
            [self.grading]
        )

        self.assertEqual(selected, self.grading)

    def test_missing_grading_system(self):

        self.assertIsNone(
            select_grading_system(
                self.programme,
                []
            )
        )

    def test_wrong_regulation(self):

        self.grading.regulation = "2024"

        self.assertIsNone(
            select_grading_system(
                self.programme,
                [self.grading]
            )
        )

    def test_wrong_university(self):

        self.grading.university_id = "other-university"

        self.assertIsNone(
            select_grading_system(
                self.programme,
                [self.grading]
            )
        )

    def test_ambiguous_grading_system(self):

        with self.assertRaises(ValueError):

            select_grading_system(
                self.programme,
                [self.grading, self.grading]
            )

    def test_resolved_grading_system(self):

        result = resolve_profile_grading_systems(
            [self.profile],
            [self.programme],
            [self.grading]
        )

        self.assertEqual(
            result[self.profile.profile_id],
            self.grading
        )

    def test_missing_profile_programme(self):

        self.profile.programme_id = "missing-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_course_semester(self):

        self.course.semester_id = "missing-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_course_grade(self):

        self.course.grade_points = 11

        with self.assertRaises(ValueError):

            self.validate()

    def test_grade_mismatch(self):

        self.course.letter_grade = "A+"
        self.course.grade_points = 8

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_reported_gpa(self):

        self.semester.reported_gpa = 11

        with self.assertRaises(ValueError):

            self.validate()

    def test_grading_configured(self):

        self.assertTrue(
            self.readiness()["grading_configured"]
        )

    def test_grading_verified(self):

        self.assertTrue(
            self.readiness()["grading_verified"]
        )

    def test_cgpa_data_ready(self):

        self.assertTrue(
            self.readiness()["cgpa_data_ready"]
        )

    def test_completed_credits(self):

        self.assertEqual(
            self.readiness()["completed_gpa_credits"],
            4
        )

    def test_unverified_grading(self):

        self.grading.mark_unverified()

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_no_grading_configuration(self):

        self.dataset["grading_systems"] = []

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_unknown_course_credits(self):

        self.course.credits = None

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_unknown_gpa_inclusion(self):

        self.course.include_in_gpa = None

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_missing_course_grade(self):

        self.course.clear_grade()

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_excluded_course(self):

        self.course.include_in_gpa = False

        self.assertEqual(
            self.readiness()["completed_gpa_credits"],
            0
        )

    def test_zero_credit_course(self):

        self.course.credits = 0

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_no_completed_courses(self):

        self.course.status = "in_progress"

        self.assertFalse(
            self.readiness()["cgpa_data_ready"]
        )

    def test_marks_prediction_ready(self):

        assessment = Assessment(
            course_id=self.course.course_id,
            name="Final Examination",
            maximum_marks=100,
            weightage=100,
            obtained_marks=90
        )

        self.dataset["assessments"] = [assessment]

        self.assertIn(
            self.course.course_id,
            self.readiness()[
                "marks_prediction_ready_courses"
            ]
        )

    def test_incomplete_assessment(self):

        assessment = Assessment(
            course_id=self.course.course_id,
            name="Final Examination",
            maximum_marks=100
        )

        self.dataset["assessments"] = [assessment]

        self.assertEqual(
            self.readiness()[
                "marks_prediction_ready_courses"
            ],
            []
        )

    def test_invalid_assessment_relationship(self):

        assessment = Assessment(
            course_id="missing-course",
            name="Examination"
        )

        self.dataset["assessments"] = [assessment]

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_syllabus_unit(self):

        unit = SyllabusUnit(
            "missing-course",
            1,
            "Introduction"
        )

        self.dataset["units"] = [unit]

        with self.assertRaises(ValueError):

            self.validate()

    def test_valid_topic_graph(self):

        unit = SyllabusUnit(
            self.course.course_id,
            1,
            "Python Basics"
        )

        first = Topic(
            unit.unit_id,
            "Variables",
            1
        )

        second = Topic(
            unit.unit_id,
            "Loops",
            2,
            prerequisite_topic_ids=[
                first.topic_id
            ]
        )

        self.dataset["units"] = [unit]
        self.dataset["topics"] = [first, second]

        result = self.validate()

        self.assertEqual(
            result["topic_graph"]["learning_order_titles"],
            ["Variables", "Loops"]
        )

    def test_circular_topic_dependency(self):

        unit = SyllabusUnit(
            self.course.course_id,
            1,
            "Python Basics"
        )

        first = Topic(unit.unit_id, "Variables", 1)

        second = Topic(
            unit.unit_id,
            "Loops",
            2,
            prerequisite_topic_ids=[
                first.topic_id
            ]
        )

        first.add_prerequisite(second.topic_id)

        self.dataset["units"] = [unit]
        self.dataset["topics"] = [first, second]

        with self.assertRaises(ValueError):

            self.validate()

    def test_warning_generation(self):

        self.grading.mark_unverified()

        self.assertGreater(
            self.validate()["total_warnings"],
            0
        )

    def test_warning_count_consistency(self):

        result = self.validate()

        self.assertEqual(
            result["total_warnings"],
            len(result["warnings"])
        )

    def test_empty_syllabus_allowed(self):

        self.assertEqual(
            self.validate()["syllabus"]["total_topics"],
            0
        )


if __name__ == "__main__":

    unittest.main()