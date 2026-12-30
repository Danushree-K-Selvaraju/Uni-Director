# Uni Director - Syllabus Document Model Tests

import unittest
import hashlib

from datetime import datetime

from models.syllabus_document import SyllabusDocument


class TestSyllabusDocument(unittest.TestCase):

    def setUp(self):

        self.document = SyllabusDocument(
            profile_id="sample-profile-id",
            original_filename="Syllabus.pdf"
        )

    def test_create_document(self):

        self.assertEqual(
            self.document.original_filename,
            "Syllabus.pdf"
        )

    def test_generated_document_id(self):

        self.assertTrue(
            self.document.document_id
        )

    def test_unique_document_ids(self):

        another_document = SyllabusDocument(
            "sample-profile-id",
            "Another.pdf"
        )

        self.assertNotEqual(
            self.document.document_id,
            another_document.document_id
        )

    def test_invalid_file_extension(self):

        with self.assertRaises(ValueError):

            SyllabusDocument(
                "sample-profile-id",
                "Syllabus.docx"
            )

    def test_uppercase_pdf_extension(self):

        document = SyllabusDocument(
            "sample-profile-id",
            "Syllabus.PDF"
        )

        self.assertEqual(
            document.original_filename,
            "Syllabus.PDF"
        )

    def test_empty_filename(self):

        with self.assertRaises(ValueError):

            SyllabusDocument(
                "sample-profile-id",
                ""
            )

    def test_filename_with_directory(self):

        with self.assertRaises(ValueError):

            SyllabusDocument(
                "sample-profile-id",
                "../Syllabus.pdf"
            )

    def test_empty_profile_id(self):

        with self.assertRaises(ValueError):

            SyllabusDocument(
                "",
                "Syllabus.pdf"
            )

    def test_default_extraction_status(self):

        self.assertEqual(
            self.document.extraction_status,
            "uploaded"
        )

    def test_default_verification_status(self):

        self.assertEqual(
            self.document.verification_status,
            "pending_review"
        )

    def test_custom_document_type(self):

        document = SyllabusDocument(
            "sample-profile-id",
            "Regulations.pdf",
            document_type="Academic Regulations"
        )

        self.assertEqual(
            document.document_type,
            "Academic Regulations"
        )

    def test_invalid_file_size(self):

        with self.assertRaises(ValueError):

            SyllabusDocument(
                "sample-profile-id",
                "Syllabus.pdf",
                file_size_bytes=-100
            )

    def test_update_file_metadata(self):

        file_hash = hashlib.sha256(
            b"Sample contents"
        ).hexdigest()

        self.document.update_file_metadata(
            100,
            file_hash
        )

        self.assertEqual(
            self.document.file_size_bytes,
            100
        )

        self.assertEqual(
            self.document.file_hash,
            file_hash
        )

    def test_invalid_file_hash(self):

        with self.assertRaises(ValueError):

            self.document.update_file_metadata(
                100,
                "invalid-hash"
            )

    def test_start_extraction(self):

        self.document.start_extraction()

        self.assertEqual(
            self.document.extraction_status,
            "processing"
        )

    def test_complete_extraction(self):

        self.document.start_extraction()

        self.document.complete_extraction(
            "Sample extracted syllabus",
            10
        )

        self.assertEqual(
            self.document.extraction_status,
            "extracted"
        )

        self.assertEqual(
            self.document.total_pages,
            10
        )

    def test_complete_without_starting(self):

        with self.assertRaises(ValueError):

            self.document.complete_extraction(
                "Sample text",
                10
            )

    def test_empty_extracted_text(self):

        self.document.start_extraction()

        with self.assertRaises(ValueError):

            self.document.complete_extraction(
                "",
                10
            )

    def test_invalid_page_count(self):

        self.document.start_extraction()

        with self.assertRaises(ValueError):

            self.document.complete_extraction(
                "Sample text",
                0
            )

    def test_failed_extraction(self):

        self.document.start_extraction()

        self.document.fail_extraction(
            "Unreadable document"
        )

        self.assertEqual(
            self.document.extraction_status,
            "failed"
        )

        self.assertEqual(
            self.document.error_message,
            "Unreadable document"
        )

    def test_retry_extraction(self):

        self.document.start_extraction()

        self.document.fail_extraction(
            "Extraction failed"
        )

        self.document.start_extraction()

        self.assertEqual(
            self.document.extraction_status,
            "processing"
        )

        self.assertEqual(
            self.document.error_message,
            ""
        )

    def test_mark_verified(self):

        self.document.start_extraction()

        self.document.complete_extraction(
            "Sample text",
            5
        )

        self.document.mark_verified()

        self.assertEqual(
            self.document.verification_status,
            "verified"
        )

    def test_verify_before_extraction(self):

        with self.assertRaises(ValueError):

            self.document.mark_verified()

    def test_mark_needs_correction(self):

        self.document.start_extraction()

        self.document.complete_extraction(
            "Sample text",
            5
        )

        self.document.mark_needs_correction()

        self.assertEqual(
            self.document.verification_status,
            "needs_correction"
        )

    def test_document_not_ready(self):

        self.assertFalse(
            self.document.is_ready_for_use()
        )

    def test_document_ready(self):

        self.document.start_extraction()

        self.document.complete_extraction(
            "Sample text",
            5
        )

        self.document.mark_verified()

        self.assertTrue(
            self.document.is_ready_for_use()
        )

    def test_reextraction_resets_verification(self):

        self.document.start_extraction()

        self.document.complete_extraction(
            "Sample text",
            5
        )

        self.document.mark_verified()

        self.document.start_extraction()

        self.assertEqual(
            self.document.verification_status,
            "pending_review"
        )

        self.assertFalse(
            self.document.is_ready_for_use()
        )

    def test_upload_timestamp(self):

        self.assertIsInstance(
            self.document.uploaded_at,
            datetime
        )

        self.assertIsNotNone(
            self.document.uploaded_at.utcoffset()
        )

    def test_dictionary_conversion(self):

        result = self.document.to_dict()

        self.assertEqual(
            result["original_filename"],
            "Syllabus.pdf"
        )

    def test_timestamp_serialization(self):

        result = self.document.to_dict()

        self.assertIsInstance(
            result["uploaded_at"],
            str
        )


if __name__ == "__main__":

    unittest.main()