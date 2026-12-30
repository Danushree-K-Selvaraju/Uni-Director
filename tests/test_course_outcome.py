# Uni Director - Course Outcome Model Tests

import unittest

from models.course_outcome import CourseOutcome
from models.topic import Topic


class TestCourseOutcome(unittest.TestCase):

    def setUp(self):

        self.outcome = CourseOutcome(
            course_id="sample-course-id",
            outcome_code="CO1",
            description="Explain OOP concepts.",
            outcome_number=1
        )

    def test_create_outcome(self):

        self.assertEqual(
            self.outcome.outcome_code,
            "CO1"
        )

    def test_generated_id(self):

        self.assertTrue(
            self.outcome.outcome_id
        )

    def test_unique_ids(self):

        another = CourseOutcome(
            "course-1",
            "CO2",
            "Apply OOP concepts.",
            2
        )

        self.assertNotEqual(
            self.outcome.outcome_id,
            another.outcome_id
        )

    def test_empty_course_id(self):

        with self.assertRaises(ValueError):

            CourseOutcome(
                "",
                "CO1",
                "Explain OOP.",
                1
            )

    def test_empty_outcome_code(self):

        with self.assertRaises(ValueError):

            CourseOutcome(
                "course-1",
                "",
                "Explain OOP.",
                1
            )

    def test_empty_description(self):

        with self.assertRaises(ValueError):

            CourseOutcome(
                "course-1",
                "CO1",
                "",
                1
            )

    def test_invalid_outcome_number(self):

        with self.assertRaises(ValueError):

            CourseOutcome(
                "course-1",
                "CO1",
                "Explain OOP.",
                0
            )

    def test_fractional_outcome_number(self):

        with self.assertRaises(ValueError):

            CourseOutcome(
                "course-1",
                "CO1",
                "Explain OOP.",
                1.5
            )

    def test_default_cognitive_level(self):

        self.assertIsNone(
            self.outcome.cognitive_level
        )

    def test_custom_cognitive_level(self):

        self.outcome.update_cognitive_level("K3")

        self.assertEqual(
            self.outcome.cognitive_level,
            "K3"
        )

    def test_remove_cognitive_level(self):

        self.outcome.update_cognitive_level("Apply")

        self.outcome.update_cognitive_level(None)

        self.assertIsNone(
            self.outcome.cognitive_level
        )

    def test_invalid_cognitive_level(self):

        with self.assertRaises(ValueError):

            self.outcome.update_cognitive_level(3)

    def test_update_outcome_code(self):

        self.outcome.update_outcome_code("CLO1")

        self.assertEqual(
            self.outcome.outcome_code,
            "CLO1"
        )

    def test_update_description(self):

        self.outcome.update_description(
            "Apply OOP concepts."
        )

        self.assertEqual(
            self.outcome.description,
            "Apply OOP concepts."
        )

    def test_update_outcome_number(self):

        self.outcome.update_outcome_number(3)

        self.assertEqual(
            self.outcome.outcome_number,
            3
        )

    def test_default_topic_list(self):

        self.assertEqual(
            self.outcome.associated_topic_ids,
            []
        )

    def test_add_topic(self):

        self.outcome.add_topic("topic-1")

        self.assertEqual(
            self.outcome.associated_topic_ids,
            ["topic-1"]
        )

    def test_duplicate_topics(self):

        self.outcome.add_topic("topic-1")

        self.outcome.add_topic("topic-1")

        self.assertEqual(
            self.outcome.associated_topic_ids,
            ["topic-1"]
        )

    def test_remove_topic(self):

        self.outcome.add_topic("topic-1")

        self.outcome.remove_topic("topic-1")

        self.assertEqual(
            self.outcome.associated_topic_ids,
            []
        )

    def test_has_topic(self):

        self.outcome.add_topic("topic-1")

        self.assertTrue(
            self.outcome.has_topic("topic-1")
        )

    def test_missing_topic(self):

        self.assertFalse(
            self.outcome.has_topic("topic-5")
        )

    def test_topic_count(self):

        self.outcome.update_associated_topics([
            "topic-1",
            "topic-2",
            "topic-3"
        ])

        self.assertEqual(
            self.outcome.get_topic_count(),
            3
        )

    def test_invalid_topic_collection(self):

        with self.assertRaises(ValueError):

            self.outcome.update_associated_topics(
                "topic-1"
            )

    def test_empty_topic_id(self):

        with self.assertRaises(ValueError):

            self.outcome.add_topic("")

    def test_independent_topic_lists(self):

        another = CourseOutcome(
            "course-1",
            "CO2",
            "Apply OOP.",
            2
        )

        self.outcome.add_topic("topic-1")

        self.assertEqual(
            another.associated_topic_ids,
            []
        )

    def test_update_source(self):

        self.outcome.update_source(
            "document-1",
            12,
            14
        )

        self.assertEqual(
            self.outcome.source_document_id,
            "document-1"
        )

        self.assertEqual(
            self.outcome.source_page_end,
            14
        )

    def test_invalid_source_range(self):

        with self.assertRaises(ValueError):

            self.outcome.update_source(
                "document-1",
                14,
                12
            )

    def test_default_verification(self):

        self.assertFalse(
            self.outcome.is_verified
        )

    def test_mark_verified(self):

        self.outcome.mark_verified()

        self.assertTrue(
            self.outcome.is_verified
        )

    def test_mark_unverified(self):

        self.outcome.mark_verified()

        self.outcome.mark_unverified()

        self.assertFalse(
            self.outcome.is_verified
        )

    def test_description_resets_verification(self):

        self.outcome.mark_verified()

        self.outcome.update_description(
            "Develop OOP applications."
        )

        self.assertFalse(
            self.outcome.is_verified
        )

    def test_topic_update_resets_verification(self):

        self.outcome.mark_verified()

        self.outcome.add_topic("topic-1")

        self.assertFalse(
            self.outcome.is_verified
        )

    def test_dictionary_conversion(self):

        result = self.outcome.to_dict()

        self.assertEqual(
            result["outcome_code"],
            "CO1"
        )

    def test_dictionary_copy_safety(self):

        self.outcome.add_topic("topic-1")

        result = self.outcome.to_dict()

        result["associated_topic_ids"].append(
            "topic-2"
        )

        self.assertEqual(
            self.outcome.associated_topic_ids,
            ["topic-1"]
        )

    def test_topic_integration(self):

        topic = Topic(
            unit_id="sample-unit-id",
            title="Inheritance",
            topic_number=1
        )

        self.outcome.add_topic(topic.topic_id)

        self.assertTrue(
            self.outcome.has_topic(topic.topic_id)
        )


if __name__ == "__main__":

    unittest.main()