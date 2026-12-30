# Uni Director - Academic Model Tests

import unittest

from models.university import University
from models.programme import Programme


class TestUniversity(unittest.TestCase):

    def test_create_university(self):

        university = University("Sample University", "India")

        self.assertEqual(
            university.name,
            "Sample University"
        )

        self.assertTrue(university.university_id)

    def test_unique_ids(self):

        u1 = University("University A", "India")
        u2 = University("University B", "India")

        self.assertNotEqual(
            u1.university_id,
            u2.university_id
        )

    def test_empty_name(self):

        with self.assertRaises(ValueError):

            University("", "India")

    def test_dictionary_conversion(self):

        university = University("Sample University", "India")

        self.assertEqual(
            university.to_dict()["country"],
            "India"
        )


class TestProgramme(unittest.TestCase):

    def setUp(self):

        self.university = University(
            "Sample University",
            "India"
        )

    def test_create_programme(self):

        programme = Programme(
            self.university.university_id,
            "B.Tech",
            "CSE",
            "Sample Regulation",
            8
        )

        self.assertEqual(programme.total_semesters, 8)

        self.assertIsNone(programme.total_credits)

    def test_university_relationship(self):

        programme = Programme(
            self.university.university_id,
            "B.Tech",
            "CSE",
            "Sample Regulation",
            8
        )

        self.assertEqual(
            programme.university_id,
            self.university.university_id
        )

    def test_invalid_semesters(self):

        with self.assertRaises(ValueError):

            Programme(
                self.university.university_id,
                "B.Tech",
                "CSE",
                "Sample Regulation",
                0
            )

    def test_known_total_credits(self):

        programme = Programme(
            self.university.university_id,
            "B.Tech",
            "CSE",
            "Sample Regulation",
            8,
            160
        )

        self.assertEqual(programme.total_credits, 160)

    def test_negative_total_credits(self):

        with self.assertRaises(ValueError):

            Programme(
                self.university.university_id,
                "B.Tech",
                "CSE",
                "Sample Regulation",
                8,
                -160
            )


if __name__ == "__main__":
    unittest.main()