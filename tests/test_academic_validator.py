# Uni Director - Academic Relationship Validation Tests

import unittest

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course

from core.academic_validator import (
    build_lookup,
    validate_academic_structure
)


class TestAcademicValidator(unittest.TestCase):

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

        self.student = Student(
            "Sample Student"
        )

        self.profile = AcademicProfile(
            student_id=self.student.student_id,
            programme_id=self.programme.programme_id,
            admission_year=2026,
            current_semester=2,
            maximum_grade_point=10
        )

        self.semester = Semester(
            profile_id=self.profile.profile_id,
            semester_number=2
        )

        self.course = Course(
            semester_id=self.semester.semester_id,
            course_name="Java Programming",
            course_code="CSE101",
            credits=4
        )

        self.universities = [self.university]
        self.programmes = [self.programme]
        self.students = [self.student]
        self.profiles = [self.profile]
        self.semesters = [self.semester]
        self.courses = [self.course]

    # Reusable validation method

    def validate(self):

        return validate_academic_structure(
            self.universities,
            self.programmes,
            self.students,
            self.profiles,
            self.semesters,
            self.courses
        )

    def test_valid_structure(self):

        result = self.validate()

        self.assertTrue(result["is_valid"])

    def test_record_count(self):

        result = self.validate()

        self.assertEqual(
            result["total_courses"],
            1
        )

    def test_build_lookup(self):

        lookup = build_lookup(
            self.universities,
            "university_id"
        )

        self.assertIs(
            lookup[self.university.university_id],
            self.university
        )

    def test_duplicate_university_id(self):

        self.universities.append(
            self.university
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_programme_id(self):

        self.programmes.append(
            self.programme
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_student_id(self):

        self.students.append(
            self.student
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_profile_id(self):

        self.profiles.append(
            self.profile
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_semester_id(self):

        self.semesters.append(
            self.semester
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_course_id(self):

        self.courses.append(
            self.course
        )

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_university(self):

        self.programme.university_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_student(self):

        self.profile.student_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_programme(self):

        self.profile.programme_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_current_semester(self):

        self.profile.current_semester = 10

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_academic_profile(self):

        self.semester.profile_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_semester_exceeds_duration(self):

        self.semester.semester_number = 9

        with self.assertRaises(ValueError):

            self.validate()

    def test_missing_semester(self):

        self.course.semester_id = "invalid-id"

        with self.assertRaises(ValueError):

            self.validate()

    def test_duplicate_semester_number(self):

        another = Semester(
            profile_id=self.profile.profile_id,
            semester_number=2
        )

        self.semesters.append(another)

        with self.assertRaises(ValueError):

            self.validate()

    def test_different_semester_numbers(self):

        another = Semester(
            profile_id=self.profile.profile_id,
            semester_number=3
        )

        self.semesters.append(another)

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_same_semester_different_profiles(self):

        another_student = Student(
            "Another Student"
        )

        self.students.append(
            another_student
        )

        another_profile = AcademicProfile(
            student_id=another_student.student_id,
            programme_id=self.programme.programme_id,
            admission_year=2026,
            current_semester=2,
            maximum_grade_point=10
        )

        self.profiles.append(
            another_profile
        )

        another_semester = Semester(
            profile_id=another_profile.profile_id,
            semester_number=2
        )

        self.semesters.append(
            another_semester
        )

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_duplicate_course_code(self):

        another = Course(
            semester_id=self.semester.semester_id,
            course_name="Another Course",
            course_code="CSE101"
        )

        self.courses.append(another)

        with self.assertRaises(ValueError):

            self.validate()

    def test_case_insensitive_duplicate_code(self):

        another = Course(
            semester_id=self.semester.semester_id,
            course_name="Another Course",
            course_code="cse101"
        )

        self.courses.append(another)

        with self.assertRaises(ValueError):

            self.validate()

    def test_same_code_different_semesters(self):

        another_semester = Semester(
            profile_id=self.profile.profile_id,
            semester_number=3
        )

        self.semesters.append(
            another_semester
        )

        another_course = Course(
            semester_id=another_semester.semester_id,
            course_name="Another Course",
            course_code="CSE101"
        )

        self.courses.append(
            another_course
        )

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_missing_course_codes_allowed(self):

        self.course.course_code = ""

        another = Course(
            semester_id=self.semester.semester_id,
            course_name="Another Course"
        )

        self.courses.append(another)

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_invalid_reported_gpa(self):

        self.semester.reported_gpa = 11

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_course_grade_points(self):

        self.course.grade_points = 12

        with self.assertRaises(ValueError):

            self.validate()

    def test_invalid_target_cgpa(self):

        self.profile.target_cgpa = 11

        with self.assertRaises(ValueError):

            self.validate()

    def test_dynamic_programme_duration(self):

        self.programme.total_semesters = 6

        self.semester.semester_number = 6

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_four_point_grading_scale(self):

        self.profile.maximum_grade_point = 4

        self.course.grade_points = 3.5

        self.semester.reported_gpa = 3.8

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_exceed_four_point_scale(self):

        self.profile.maximum_grade_point = 4

        self.course.grade_points = 5

        with self.assertRaises(ValueError):

            self.validate()

    def test_empty_academic_structure(self):

        result = validate_academic_structure(
            [],
            [],
            [],
            [],
            [],
            []
        )

        self.assertTrue(result["is_valid"])

        self.assertEqual(
            result["total_courses"],
            0
        )


if __name__ == "__main__":

    unittest.main()