# Uni Director - Syllabus Unit Tests

import unittest

from models.syllabus_unit import SyllabusUnit


class TestSyllabusUnit(unittest.TestCase):

    def setUp(self):

        self.unit = SyllabusUnit(
            course_id="sample-course-id",
            unit_number=1,
            title="Introduction to OOP",
            teaching_hours=8
        )

    def test_create_unit(self):

        self.assertEqual(
            self.unit.title,
            "Introduction to OOP"
        )

    def test_generated_id(self):

        self.assertTrue(self.unit.unit_id)

    def test_unique_ids(self):

        another_unit = SyllabusUnit(
            "sample-course-id",
            2,
            "Inheritance"
        )

        self.assertNotEqual(
            self.unit.unit_id,
            another_unit.unit_id
        )

    def test_empty_course_id(self):

        with self.assertRaises(ValueError):

            SyllabusUnit("", 1, "Introduction")

    def test_empty_title(self):

        with self.assertRaises(ValueError):

            SyllabusUnit("course-1", 1, "")

    def test_invalid_unit_number(self):

        with self.assertRaises(ValueError):

            SyllabusUnit(
                "course-1",
                0,
                "Introduction"
            )

    def test_fractional_unit_number(self):

        with self.assertRaises(ValueError):

            SyllabusUnit(
                "course-1",
                1.5,
                "Introduction"
            )

    def test_unknown_teaching_hours(self):

        unit = SyllabusUnit(
            "course-1",
            1,
            "Introduction"
        )

        self.assertIsNone(unit.teaching_hours)

    def test_negative_teaching_hours(self):

        with self.assertRaises(ValueError):

            self.unit.update_teaching_hours(-5)

    def test_zero_teaching_hours(self):

        self.unit.update_teaching_hours(0)

        self.assertEqual(
            self.unit.teaching_hours,
            0
        )

    def test_update_teaching_hours(self):

        self.unit.update_teaching_hours(12)

        self.assertEqual(
            self.unit.teaching_hours,
            12
        )

    def test_update_title(self):

        self.unit.update_title("Updated Title")

        self.assertEqual(
            self.unit.title,
            "Updated Title"
        )

    def test_update_description(self):

        self.unit.update_description(
            "Updated description"
        )

        self.assertEqual(
            self.unit.description,
            "Updated description"
        )

    def test_update_unit_number(self):

        self.unit.update_unit_number(3)

        self.assertEqual(
            self.unit.unit_number,
            3
        )

    def test_default_display_label(self):

        self.assertEqual(
            self.unit.get_display_label(),
            "Unit 1"
        )

    def test_custom_display_label(self):

        self.unit.update_unit_label("Module I")

        self.assertEqual(
            self.unit.get_display_label(),
            "Module I"
        )

    def test_update_source(self):

        self.unit.update_source(
            "document-1",
            12,
            14
        )

        self.assertEqual(
            self.unit.source_document_id,
            "document-1"
        )

        self.assertEqual(
            self.unit.source_page_start,
            12
        )

        self.assertEqual(
            self.unit.source_page_end,
            14
        )

    def test_single_source_page(self):

        self.unit.update_source(
            "document-1",
            12
        )

        self.assertEqual(
            self.unit.source_page_end,
            12
        )

    def test_source_page_count(self):

        self.unit.update_source(
            "document-1",
            12,
            14
        )

        self.assertEqual(
            self.unit.get_source_page_count(),
            3
        )

    def test_unknown_source_page_count(self):

        self.assertIsNone(
            self.unit.get_source_page_count()
        )

    def test_invalid_page_range(self):

        with self.assertRaises(ValueError):

            self.unit.update_source(
                "document-1",
                14,
                12
            )

    def test_page_without_document(self):

        with self.assertRaises(ValueError):

            self.unit.update_source(
                None,
                12,
                14
            )

    def test_end_page_without_start(self):

        with self.assertRaises(ValueError):

            self.unit.update_source(
                "document-1",
                None,
                14
            )

    def test_default_verification(self):

        self.assertFalse(
            self.unit.is_verified
        )

    def test_mark_verified(self):

        self.unit.mark_verified()

        self.assertTrue(
            self.unit.is_verified
        )

    def test_mark_unverified(self):

        self.unit.mark_verified()

        self.unit.mark_unverified()

        self.assertFalse(
            self.unit.is_verified
        )

    def test_title_update_resets_verification(self):

        self.unit.mark_verified()

        self.unit.update_title("New Title")

        self.assertFalse(
            self.unit.is_verified
        )

    def test_hours_update_resets_verification(self):

        self.unit.mark_verified()

        self.unit.update_teaching_hours(10)

        self.assertFalse(
            self.unit.is_verified
        )

    def test_source_update_resets_verification(self):

        self.unit.mark_verified()

        self.unit.update_source(
            "document-1",
            12
        )

        self.assertFalse(
            self.unit.is_verified
        )

    def test_dictionary_conversion(self):

        result = self.unit.to_dict()

        self.assertEqual(
            result["title"],
            "Introduction to OOP"
        )

        self.assertEqual(
            result["teaching_hours"],
            8
        )


if __name__ == "__main__":

    unittest.main()