# Uni Director - Syllabus Document Model

from dataclasses import dataclass, field
from uuid import uuid4
from datetime import datetime, timezone
from pathlib import PurePath

from core.validators import (
    validate_text,
    validate_positive_integer
)


@dataclass
class SyllabusDocument:

    profile_id: str
    original_filename: str

    storage_path: str = ""
    document_type: str = "syllabus"

    file_size_bytes: int | None = None
    file_hash: str = ""

    total_pages: int | None = None
    extracted_text: str | None = None

    extraction_status: str = "uploaded"
    verification_status: str = "pending_review"

    error_message: str = ""

    uploaded_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    document_id: str = ""

    def __post_init__(self):

        # Validate academic profile reference

        self.profile_id = validate_text(
            self.profile_id,
            "Academic profile ID"
        )

        # Validate original filename

        self.original_filename = validate_text(
            self.original_filename,
            "Original filename"
        )

        # Validate PDF extension

        if PurePath(self.original_filename).suffix.lower() != ".pdf":

            raise ValueError(
                "Only PDF documents are currently supported."
            )

        # Reject filenames containing directory paths

        if (
            "/" in self.original_filename
            or "\\" in self.original_filename
        ):

            raise ValueError(
                "Original filename must not contain a directory path."
            )

        # Validate storage path

        if not isinstance(self.storage_path, str):

            raise ValueError(
                "Storage path must be text."
            )

        self.storage_path = self.storage_path.strip()

        # Validate document type

        self.document_type = validate_text(
            self.document_type,
            "Document type"
        )

        # Validate file size

        if self.file_size_bytes is not None:

            validate_positive_integer(
                self.file_size_bytes,
                "File size"
            )

        # Validate file hash

        self.file_hash = self.validate_file_hash(
            self.file_hash
        )

        # Validate page count

        if self.total_pages is not None:

            validate_positive_integer(
                self.total_pages,
                "Total pages"
            )

        # Validate extracted text

        if self.extracted_text is not None:

            self.extracted_text = validate_text(
                self.extracted_text,
                "Extracted text"
            )

        # Validate document statuses

        self.extraction_status = (
            self.validate_extraction_status(
                self.extraction_status
            )
        )

        self.verification_status = (
            self.validate_verification_status(
                self.verification_status
            )
        )

        # Validate error message

        if not isinstance(self.error_message, str):

            raise ValueError(
                "Error message must be text."
            )

        self.error_message = self.error_message.strip()

        # Validate upload timestamp

        if not isinstance(self.uploaded_at, datetime):

            raise ValueError(
                "Upload timestamp must be a datetime object."
            )

        if self.uploaded_at.utcoffset() is None:

            raise ValueError(
                "Upload timestamp must contain timezone information."
            )

        # Validate consistency between extraction state and data

        if self.extraction_status == "extracted":

            if (
                self.extracted_text is None
                or self.total_pages is None
            ):

                raise ValueError(
                    "Extracted documents require text and page count."
                )

        elif self.extracted_text is not None:

            raise ValueError(
                "Extracted text requires extracted status."
            )

        # Validate failed extraction

        if self.extraction_status == "failed":

            if not self.error_message:

                raise ValueError(
                    "Failed extraction requires an error message."
                )

        elif self.error_message:

            raise ValueError(
                "Error messages require failed extraction status."
            )

        # Validate verification consistency

        if (
            self.verification_status != "pending_review"
            and self.extraction_status != "extracted"
        ):

            raise ValueError(
                "Only extracted documents can be reviewed."
            )

        # Generate document ID

        if self.document_id == "":

            self.document_id = str(uuid4())

        else:

            self.document_id = validate_text(
                self.document_id,
                "Document ID"
            )

    # Validate extraction status

    @staticmethod
    def validate_extraction_status(status):

        status = validate_text(
            status,
            "Extraction status"
        ).lower()

        allowed_statuses = {
            "uploaded",
            "processing",
            "extracted",
            "failed"
        }

        if status not in allowed_statuses:

            raise ValueError(
                "Invalid extraction status."
            )

        return status

    # Validate verification status

    @staticmethod
    def validate_verification_status(status):

        status = validate_text(
            status,
            "Verification status"
        ).lower()

        allowed_statuses = {
            "pending_review",
            "verified",
            "needs_correction"
        }

        if status not in allowed_statuses:

            raise ValueError(
                "Invalid verification status."
            )

        return status

    # Validate SHA-256 file hash

    @staticmethod
    def validate_file_hash(file_hash):

        if not isinstance(file_hash, str):

            raise ValueError(
                "File hash must be text."
            )

        file_hash = file_hash.strip().lower()

        if file_hash == "":

            return ""

        hexadecimal_characters = "0123456789abcdef"

        if (
            len(file_hash) != 64
            or any(
                char not in hexadecimal_characters
                for char in file_hash
            )
        ):

            raise ValueError(
                "File hash must be a valid SHA-256 hash."
            )

        return file_hash

    # Record file metadata

    def update_file_metadata(
        self,
        file_size_bytes,
        file_hash
    ):

        validate_positive_integer(
            file_size_bytes,
            "File size"
        )

        validated_hash = self.validate_file_hash(
            file_hash
        )

        if not validated_hash:

            raise ValueError(
                "File hash cannot be empty."
            )

        self.file_size_bytes = file_size_bytes

        self.file_hash = validated_hash

    # Start document extraction

    def start_extraction(self):

        if self.extraction_status not in {
            "uploaded",
            "failed",
            "extracted"
        }:

            raise ValueError(
                "Document extraction is already in progress."
            )

        self.extraction_status = "processing"

        self.verification_status = "pending_review"

        self.extracted_text = None

        self.total_pages = None

        self.error_message = ""

    # Record successful extraction

    def complete_extraction(
        self,
        extracted_text,
        total_pages
    ):

        if self.extraction_status != "processing":

            raise ValueError(
                "Document extraction must be started first."
            )

        validated_text = validate_text(
            extracted_text,
            "Extracted text"
        )

        validate_positive_integer(
            total_pages,
            "Total pages"
        )

        self.extracted_text = validated_text

        self.total_pages = total_pages

        self.extraction_status = "extracted"

        self.verification_status = "pending_review"

        self.error_message = ""

    # Record extraction failure

    def fail_extraction(self, error_message):

        if self.extraction_status != "processing":

            raise ValueError(
                "No extraction is currently in progress."
            )

        self.error_message = validate_text(
            error_message,
            "Extraction error"
        )

        self.extraction_status = "failed"

        self.verification_status = "pending_review"

        self.extracted_text = None

        self.total_pages = None

    # Mark extracted document as verified

    def mark_verified(self):

        if self.extraction_status != "extracted":

            raise ValueError(
                "Document must be extracted before verification."
            )

        self.verification_status = "verified"

    # Mark document as requiring correction

    def mark_needs_correction(self):

        if self.extraction_status != "extracted":

            raise ValueError(
                "Document must be extracted before review."
            )

        self.verification_status = "needs_correction"

    # Check document readiness

    def is_ready_for_use(self):

        return (
            self.extraction_status == "extracted"
            and self.verification_status == "verified"
        )

    # Convert document into dictionary

    def to_dict(self):

        return {
            "document_id": self.document_id,
            "profile_id": self.profile_id,
            "original_filename": self.original_filename,
            "storage_path": self.storage_path,
            "document_type": self.document_type,
            "file_size_bytes": self.file_size_bytes,
            "file_hash": self.file_hash,
            "total_pages": self.total_pages,
            "extracted_text": self.extracted_text,
            "extraction_status": self.extraction_status,
            "verification_status": self.verification_status,
            "error_message": self.error_message,
            "uploaded_at": self.uploaded_at.isoformat()
        }