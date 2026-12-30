# Uni Director - Student and Academic Profile Tests

import unittest

from models.student import Student
from models.academic_profile import AcademicProfile


class TestStudent(unittest.TestCase):

    def test_create_student(self):

        student = Student(
            "Sample Student",
            "student@example.com"
        )

        self.assertEqual(
            student.full_name,
            "Sample Student"
        )

    def test_generated_student_id(self):

        student = Student("Sample Student")

        self.assertTrue(student.student_id)

    def test_unique_student_ids(self):

        student1 = Student("Student A")
        student2 = Student("Student B")

        self.assertNotEqual(
            student1.student_id,
            student2.student_id
        )

    def test_empty_name(self):

        with self.assertRaises(ValueError):
            Student("")

    def test_invalid_email(self):

        with self.assertRaises(ValueError):
            Student("Sample Student", "invalid-email")

    def test_optional_email(self):

        student = Student("Sample Student")

        self.assertEqual(student.email, "")

    def test_dictionary_conversion(self):

        student = Student("Sample Student")

        self.assertEqual(
            student.to_dict()["full_name"],
            "Sample Student"
        )


class TestAcademicProfile(unittest.TestCase):

    def setUp(self):

        self.student = Student("Sample Student")

        self.profile = AcademicProfile(
            student_id=self.student.student_id,
            programme_id="sample-programme-id",
            admission_year=2026,
            current_semester=2,
            maximum_grade_point=10,
            target_cgpa=9.2
        )

    def test_create_profile(self):

        self.assertEqual(
            self.profile.current_semester,
            2
        )

        self.assertEqual(
            self.profile.target_cgpa,
            9.2
        )

    def test_student_relationship(self):

        self.assertEqual(
            self.profile.student_id,
            self.student.student_id
        )

    def test_update_target_cgpa(self):

        self.profile.update_target_cgpa(9.5)

        self.assertEqual(
            self.profile.target_cgpa,
            9.5
        )

    def test_invalid_target_cgpa(self):

        with self.assertRaises(ValueError):

            self.profile.update_target_cgpa(11)

    def test_remove_target_cgpa(self):

        self.profile.update_target_cgpa(None)

        self.assertIsNone(
            self.profile.target_cgpa
        )

    def test_update_semester(self):

        self.profile.update_current_semester(3, 8)

        self.assertEqual(
            self.profile.current_semester,
            3
        )

    def test_invalid_semester(self):

        with self.assertRaises(ValueError):

            self.profile.update_current_semester(9, 8)

    def test_zero_semester(self):

        with self.assertRaises(ValueError):

            self.profile.update_current_semester(0, 8)

    def test_four_point_scale(self):

        profile = AcademicProfile(
            student_id=self.student.student_id,
            programme_id="another-programme-id",
            admission_year=2026,
            current_semester=1,
            maximum_grade_point=4,
            target_cgpa=3.8
        )

        self.assertEqual(profile.target_cgpa, 3.8)

    def test_invalid_initial_target(self):

        with self.assertRaises(ValueError):

            AcademicProfile(
                student_id=self.student.student_id,
                programme_id="sample-programme-id",
                admission_year=2026,
                current_semester=1,
                maximum_grade_point=4,
                target_cgpa=9.2
            )

    def test_dictionary_conversion(self):

        result = self.profile.to_dict()

        self.assertEqual(result["target_cgpa"], 9.2)


if __name__ == "__main__":
    unittest.main()