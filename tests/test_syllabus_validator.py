# Uni Director - Syllabus Relationship Validation Tests

import unittest

from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.syllabus_document import SyllabusDocument
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic
from models.course_outcome import CourseOutcome

from core.syllabus_validator import (
    validate_syllabus_structure
)


class TestSyllabusValidator(unittest.TestCase):

    def setUp(self):

        self.profile = AcademicProfile(
            student_id="student-1",
            programme_id="programme-1",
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
            course_name="Java Programming"
        )

        self.document = SyllabusDocument(
            profile_id=self.profile.profile_id,
            original_filename="Syllabus.pdf",
            total_pages=50
        )

        self.unit = SyllabusUnit(
            course_id=self.course.course_id,
            unit_number=1,
            title="Inheritance",
            source_document_id=self.document.document_id,
            source_page_start=12,
            source_page_end=14
        )

        self.topic = Topic(
            unit_id=self.unit.unit_id,
            title="Types of Inheritance",
            topic_number=1
        )

        self.child = Topic(
            unit_id=self.unit.unit_id,
            title="Single Inheritance",
            topic_number=1,
            parent_topic_id=self.topic.topic_id
        )

        self.outcome = CourseOutcome(
            course_id=self.course.course_id,
            outcome_code="CO1",
            description="Apply inheritance.",
            outcome_number=1,
            associated_topic_ids=[
                self.topic.topic_id
            ]
        )

        self.profiles = [self.profile]
        self.semesters = [self.semester]
        self.courses = [self.course]
        self.documents = [self.document]
        self.units = [self.unit]
        self.topics = [self.topic, self.child]
        self.outcomes = [self.outcome]

    def validate(self):

        return validate_syllabus_structure(
            self.profiles,
            self.semesters,
            self.courses,
            self.documents,
            self.units,
            self.topics,
            self.outcomes
        )

    def test_valid_structure(self):

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_document_count(self):

        self.assertEqual(
            self.validate()["total_documents"],
            1
        )

    def test_topic_count(self):

        self.assertEqual(
            self.validate()["total_topics"],
            2
        )

    def test_missing_document_profile(self):

        self.document.profile_id = "invalid-id"

        with self.assertRaises(ValueError):
            self.validate()

    def test_missing_unit_course(self):

        self.unit.course_id = "invalid-id"

        with self.assertRaises(ValueError):
            self.validate()

    def test_missing_topic_unit(self):

        self.topic.unit_id = "invalid-id"

        with self.assertRaises(ValueError):
            self.validate()

    def test_missing_outcome_course(self):

        self.outcome.course_id = "invalid-id"

        with self.assertRaises(ValueError):
            self.validate()

    def test_missing_source_document(self):

        self.unit.update_source(
            "invalid-document",
            12
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_source_page_exceeds_document(self):

        self.unit.update_source(
            self.document.document_id,
            48,
            55
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_last_document_page(self):

        self.unit.update_source(
            self.document.document_id,
            50
        )

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_unknown_document_page_count(self):

        self.document.total_pages = None

        result = self.validate()

        self.assertTrue(result["is_valid"])

        self.assertEqual(
            result["unresolved_page_ranges"],
            1
        )

    def test_manual_syllabus_unit(self):

        self.unit.update_source(None)

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_duplicate_document_id(self):

        self.documents.append(self.document)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_unit_id(self):

        self.units.append(self.unit)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_topic_id(self):

        self.topics.append(self.topic)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_outcome_id(self):

        self.outcomes.append(self.outcome)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_unit_number(self):

        another = SyllabusUnit(
            self.course.course_id,
            1,
            "Another Unit"
        )

        self.units.append(another)

        with self.assertRaises(ValueError):
            self.validate()

    def test_different_unit_number(self):

        another = SyllabusUnit(
            self.course.course_id,
            2,
            "Polymorphism"
        )

        self.units.append(another)

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_duplicate_main_topic_position(self):

        another = Topic(
            self.unit.unit_id,
            "Another Topic",
            1
        )

        self.topics.append(another)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_subtopic_position(self):

        another = Topic(
            self.unit.unit_id,
            "Another Subtopic",
            1,
            parent_topic_id=self.topic.topic_id
        )

        self.topics.append(another)

        with self.assertRaises(ValueError):
            self.validate()

    def test_same_position_different_levels(self):

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_missing_parent_topic(self):

        self.child.update_parent_topic(
            "invalid-topic"
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_parent_from_different_unit(self):

        another_unit = SyllabusUnit(
            self.course.course_id,
            2,
            "Polymorphism"
        )

        self.units.append(another_unit)

        another_topic = Topic(
            another_unit.unit_id,
            "Runtime Polymorphism",
            1
        )

        self.topics.append(another_topic)

        self.child.update_parent_topic(
            another_topic.topic_id
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_missing_prerequisite(self):

        self.topic.add_prerequisite(
            "invalid-topic"
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_valid_prerequisite(self):

        self.child.add_prerequisite(
            self.topic.topic_id
        )

        self.assertTrue(
            self.validate()["is_valid"]
        )

    def test_missing_outcome_topic(self):

        self.outcome.add_topic(
            "invalid-topic"
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_outcome_code(self):

        another = CourseOutcome(
            self.course.course_id,
            "co1",
            "Another outcome",
            2
        )

        self.outcomes.append(another)

        with self.assertRaises(ValueError):
            self.validate()

    def test_duplicate_outcome_number(self):

        another = CourseOutcome(
            self.course.course_id,
            "CO2",
            "Another outcome",
            1
        )

        self.outcomes.append(another)

        with self.assertRaises(ValueError):
            self.validate()

    def test_outcome_topic_from_different_course(self):

        another_course = Course(
            self.semester.semester_id,
            "Engineering Physics"
        )

        self.courses.append(another_course)

        another_unit = SyllabusUnit(
            another_course.course_id,
            1,
            "Quantum Physics"
        )

        self.units.append(another_unit)

        another_topic = Topic(
            another_unit.unit_id,
            "Photoelectric Effect",
            1
        )

        self.topics.append(another_topic)

        self.outcome.add_topic(
            another_topic.topic_id
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_source_from_different_profile(self):

        another_profile = AcademicProfile(
            student_id="student-2",
            programme_id="programme-1",
            admission_year=2026,
            current_semester=2,
            maximum_grade_point=10
        )

        self.profiles.append(another_profile)

        another_document = SyllabusDocument(
            profile_id=another_profile.profile_id,
            original_filename="Other_Syllabus.pdf"
        )

        self.documents.append(another_document)

        self.unit.update_source(
            another_document.document_id
        )

        with self.assertRaises(ValueError):
            self.validate()

    def test_verified_unit_count(self):

        self.unit.mark_verified()

        self.assertEqual(
            self.validate()["verified_units"],
            1
        )

    def test_verified_topic_count(self):

        self.topic.mark_verified()

        self.assertEqual(
            self.validate()["verified_topics"],
            1
        )

    def test_verified_outcome_count(self):

        self.outcome.mark_verified()

        self.assertEqual(
            self.validate()["verified_outcomes"],
            1
        )

    def test_missing_course_semester(self):

        self.course.semester_id = "invalid-id"

        with self.assertRaises(ValueError):
            self.validate()

    def test_empty_syllabus_structure(self):

        result = validate_syllabus_structure(
            [], [], [], [], [], [], []
        )

        self.assertTrue(result["is_valid"])

        self.assertEqual(
            result["total_topics"],
            0
        )


if __name__ == "__main__":

    unittest.main()