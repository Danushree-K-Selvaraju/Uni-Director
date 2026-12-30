# Uni Director - Syllabus Unit Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer,
    validate_non_negative
)


@dataclass
class SyllabusUnit:

    course_id: str
    unit_number: int
    title: str

    description: str = ""
    unit_label: str = ""

    teaching_hours: float | None = None

    source_document_id: str | None = None
    source_page_start: int | None = None
    source_page_end: int | None = None

    is_verified: bool = False

    unit_id: str = ""

    def __post_init__(self):

        # Validate course reference

        self.course_id = validate_text(
            self.course_id,
            "Course ID"
        )

        # Validate unit number

        validate_positive_integer(
            self.unit_number,
            "Unit number"
        )

        # Validate unit title

        self.title = validate_text(
            self.title,
            "Unit title"
        )

        # Validate description

        if not isinstance(self.description, str):
            raise ValueError(
                "Unit description must be text."
            )

        self.description = self.description.strip()

        # Validate original unit label

        if not isinstance(self.unit_label, str):
            raise ValueError(
                "Unit label must be text."
            )

        self.unit_label = self.unit_label.strip()

        # Validate teaching hours

        if self.teaching_hours is not None:

            validate_non_negative(
                self.teaching_hours,
                "Teaching hours"
            )

        # Validate source document and page references

        (
            self.source_document_id,
            self.source_page_start,
            self.source_page_end
        ) = self.validate_source(
            self.source_document_id,
            self.source_page_start,
            self.source_page_end
        )

        # Validate verification status

        if not isinstance(self.is_verified, bool):
            raise ValueError(
                "Verification status must be True or False."
            )

        # Generate unique unit ID

        if self.unit_id == "":
            self.unit_id = str(uuid4())

        else:
            self.unit_id = validate_text(
                self.unit_id,
                "Unit ID"
            )

    # Validate source information

    @staticmethod
    def validate_source(
        document_id,
        page_start,
        page_end
    ):

        if document_id is not None:

            document_id = validate_text(
                document_id,
                "Source document ID"
            )

        if page_start is not None:

            validate_positive_integer(
                page_start,
                "Starting page"
            )

        if page_end is not None:

            validate_positive_integer(
                page_end,
                "Ending page"
            )

        # Page references require a document

        if (
            page_start is not None
            or page_end is not None
        ) and document_id is None:

            raise ValueError(
                "Page references require a source document."
            )

        # Ending page requires a starting page

        if page_end is not None and page_start is None:

            raise ValueError(
                "Starting page must be provided."
            )

        # A single page can be represented as a range

        if page_start is not None and page_end is None:

            page_end = page_start

        # Validate page order

        if page_start is not None and page_end is not None:

            if page_end < page_start:

                raise ValueError(
                    "Ending page cannot precede starting page."
                )

        return document_id, page_start, page_end

    # Update unit title

    def update_title(self, new_title):

        self.title = validate_text(
            new_title,
            "Unit title"
        )

        self.is_verified = False

    # Update unit description

    def update_description(self, new_description):

        if not isinstance(new_description, str):

            raise ValueError(
                "Unit description must be text."
            )

        self.description = new_description.strip()

        self.is_verified = False

    # Update unit number

    def update_unit_number(self, new_number):

        validate_positive_integer(
            new_number,
            "Unit number"
        )

        self.unit_number = new_number

        self.is_verified = False

    # Update original unit label

    def update_unit_label(self, new_label):

        if not isinstance(new_label, str):

            raise ValueError(
                "Unit label must be text."
            )

        self.unit_label = new_label.strip()

        self.is_verified = False

    # Update allocated teaching hours

    def update_teaching_hours(self, new_hours):

        if new_hours is not None:

            validate_non_negative(
                new_hours,
                "Teaching hours"
            )

        self.teaching_hours = new_hours

        self.is_verified = False

    # Update source document information

    def update_source(
        self,
        document_id,
        page_start=None,
        page_end=None
    ):

        (
            validated_document,
            validated_start,
            validated_end
        ) = self.validate_source(
            document_id,
            page_start,
            page_end
        )

        self.source_document_id = validated_document

        self.source_page_start = validated_start

        self.source_page_end = validated_end

        self.is_verified = False

    # Get number of referenced pages

    def get_source_page_count(self):

        if (
            self.source_page_start is None
            or self.source_page_end is None
        ):

            return None

        return (
            self.source_page_end
            - self.source_page_start
            + 1
        )

    # Get display label

    def get_display_label(self):

        if self.unit_label:

            return self.unit_label

        return f"Unit {self.unit_number}"

    # Mark unit as reviewed

    def mark_verified(self):

        self.is_verified = True

    # Remove verification status

    def mark_unverified(self):

        self.is_verified = False

    # Convert unit into dictionary

    def to_dict(self):

        return {
            "unit_id": self.unit_id,
            "course_id": self.course_id,
            "unit_number": self.unit_number,
            "title": self.title,
            "description": self.description,
            "unit_label": self.unit_label,
            "teaching_hours": self.teaching_hours,
            "source_document_id": self.source_document_id,
            "source_page_start": self.source_page_start,
            "source_page_end": self.source_page_end,
            "is_verified": self.is_verified
        }