# Uni Director - Topic Model Tests

import unittest

from models.topic import Topic


class TestTopic(unittest.TestCase):

    def setUp(self):

        self.topic = Topic(
            unit_id="sample-unit-id",
            title="Inheritance",
            topic_number=1
        )

    def test_create_topic(self):

        self.assertEqual(
            self.topic.title,
            "Inheritance"
        )

    def test_generated_id(self):

        self.assertTrue(self.topic.topic_id)

    def test_unique_ids(self):

        another = Topic(
            "sample-unit-id",
            "Polymorphism",
            2
        )

        self.assertNotEqual(
            self.topic.topic_id,
            another.topic_id
        )

    def test_empty_unit_id(self):

        with self.assertRaises(ValueError):

            Topic("", "Inheritance", 1)

    def test_empty_title(self):

        with self.assertRaises(ValueError):

            Topic("unit-1", "", 1)

    def test_invalid_topic_number(self):

        with self.assertRaises(ValueError):

            Topic("unit-1", "Inheritance", 0)

    def test_fractional_topic_number(self):

        with self.assertRaises(ValueError):

            Topic("unit-1", "Inheritance", 1.5)

    def test_default_parent(self):

        self.assertIsNone(
            self.topic.parent_topic_id
        )

    def test_main_topic(self):

        self.assertFalse(
            self.topic.is_subtopic()
        )

    def test_create_subtopic(self):

        child = Topic(
            "sample-unit-id",
            "Single Inheritance",
            1,
            parent_topic_id=self.topic.topic_id
        )

        self.assertTrue(child.is_subtopic())

    def test_self_parent(self):

        with self.assertRaises(ValueError):

            self.topic.update_parent_topic(
                self.topic.topic_id
            )

    def test_update_parent(self):

        self.topic.update_parent_topic(
            "another-topic-id"
        )

        self.assertEqual(
            self.topic.parent_topic_id,
            "another-topic-id"
        )

    def test_remove_parent(self):

        self.topic.update_parent_topic(
            "another-topic-id"
        )

        self.topic.update_parent_topic(None)

        self.assertFalse(
            self.topic.is_subtopic()
        )

    def test_add_keyword(self):

        self.topic.add_keyword("Java")

        self.assertEqual(
            self.topic.keywords,
            ["Java"]
        )

    def test_duplicate_keywords(self):

        self.topic.update_keywords(
            ["Java", "JAVA", "java"]
        )

        self.assertEqual(
            self.topic.keywords,
            ["Java"]
        )

    def test_invalid_keyword(self):

        with self.assertRaises(ValueError):

            self.topic.add_keyword("")

    def test_invalid_keyword_collection(self):

        with self.assertRaises(ValueError):

            self.topic.update_keywords("Java")

    def test_remove_keyword(self):

        self.topic.add_keyword("Java")

        self.topic.remove_keyword("JAVA")

        self.assertEqual(
            self.topic.keywords,
            []
        )

    def test_independent_keyword_lists(self):

        another = Topic(
            "unit-1",
            "Another Topic",
            2
        )

        self.topic.add_keyword("Java")

        self.assertEqual(
            another.keywords,
            []
        )

    def test_add_prerequisite(self):

        self.topic.add_prerequisite("topic-2")

        self.assertEqual(
            self.topic.prerequisite_topic_ids,
            ["topic-2"]
        )

    def test_duplicate_prerequisites(self):

        self.topic.add_prerequisite("topic-2")

        self.topic.add_prerequisite("topic-2")

        self.assertEqual(
            self.topic.prerequisite_topic_ids,
            ["topic-2"]
        )

    def test_self_prerequisite(self):

        with self.assertRaises(ValueError):

            self.topic.add_prerequisite(
                self.topic.topic_id
            )

    def test_remove_prerequisite(self):

        self.topic.add_prerequisite("topic-2")

        self.topic.remove_prerequisite("topic-2")

        self.assertEqual(
            self.topic.prerequisite_topic_ids,
            []
        )

    def test_update_title(self):

        self.topic.update_title("New Topic")

        self.assertEqual(
            self.topic.title,
            "New Topic"
        )

    def test_update_description(self):

        self.topic.update_description(
            "Updated description"
        )

        self.assertEqual(
            self.topic.description,
            "Updated description"
        )

    def test_update_topic_number(self):

        self.topic.update_topic_number(3)

        self.assertEqual(
            self.topic.topic_number,
            3
        )

    def test_update_source(self):

        self.topic.update_source(
            "document-1",
            12,
            14
        )

        self.assertEqual(
            self.topic.source_document_id,
            "document-1"
        )

        self.assertEqual(
            self.topic.source_page_end,
            14
        )

    def test_invalid_source_range(self):

        with self.assertRaises(ValueError):

            self.topic.update_source(
                "document-1",
                14,
                12
            )

    def test_default_verification(self):

        self.assertFalse(
            self.topic.is_verified
        )

    def test_mark_verified(self):

        self.topic.mark_verified()

        self.assertTrue(
            self.topic.is_verified
        )

    def test_mark_unverified(self):

        self.topic.mark_verified()

        self.topic.mark_unverified()

        self.assertFalse(
            self.topic.is_verified
        )

    def test_keyword_update_resets_verification(self):

        self.topic.mark_verified()

        self.topic.add_keyword("Java")

        self.assertFalse(
            self.topic.is_verified
        )

    def test_prerequisite_resets_verification(self):

        self.topic.mark_verified()

        self.topic.add_prerequisite("topic-2")

        self.assertFalse(
            self.topic.is_verified
        )

    def test_dictionary_conversion(self):

        result = self.topic.to_dict()

        self.assertEqual(
            result["title"],
            "Inheritance"
        )

    def test_dictionary_copy_safety(self):

        self.topic.add_keyword("Java")

        result = self.topic.to_dict()

        result["keywords"].append("Python")

        self.assertEqual(
            self.topic.keywords,
            ["Java"]
        )


if __name__ == "__main__":

    unittest.main()