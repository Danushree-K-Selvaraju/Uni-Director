# Uni Director - Course Outcome Model

from dataclasses import dataclass, field
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer
)

from models.syllabus_unit import SyllabusUnit


@dataclass
class CourseOutcome:

    course_id: str
    outcome_code: str
    description: str
    outcome_number: int

    cognitive_level: str | None = None

    associated_topic_ids: list[str] = field(
        default_factory=list
    )

    source_document_id: str | None = None
    source_page_start: int | None = None
    source_page_end: int | None = None

    is_verified: bool = False

    outcome_id: str = ""

    def __post_init__(self):

        # Validate course reference

        self.course_id = validate_text(
            self.course_id,
            "Course ID"
        )

        # Validate outcome code

        self.outcome_code = validate_text(
            self.outcome_code,
            "Outcome code"
        )

        # Validate outcome description

        self.description = validate_text(
            self.description,
            "Outcome description"
        )

        # Validate outcome number

        validate_positive_integer(
            self.outcome_number,
            "Outcome number"
        )

        # Validate optional cognitive level

        self.cognitive_level = (
            self.validate_cognitive_level(
                self.cognitive_level
            )
        )

        # Validate associated topics

        self.associated_topic_ids = (
            self.validate_topic_ids(
                self.associated_topic_ids
            )
        )

        # Validate source document references

        (
            self.source_document_id,
            self.source_page_start,
            self.source_page_end
        ) = SyllabusUnit.validate_source(
            self.source_document_id,
            self.source_page_start,
            self.source_page_end
        )

        # Validate verification status

        if not isinstance(self.is_verified, bool):

            raise ValueError(
                "Verification status must be True or False."
            )

        # Generate unique outcome ID

        if self.outcome_id == "":

            self.outcome_id = str(uuid4())

        else:

            self.outcome_id = validate_text(
                self.outcome_id,
                "Outcome ID"
            )

    # Validate cognitive level

    @staticmethod
    def validate_cognitive_level(level):

        if level is None:

            return None

        return validate_text(
            level,
            "Cognitive level"
        )

    # Validate associated topic IDs

    @staticmethod
    def validate_topic_ids(topic_ids):

        if not isinstance(topic_ids, list):

            raise ValueError(
                "Associated topic IDs must be a list."
            )

        validated_ids = []

        seen_ids = set()

        for topic_id in topic_ids:

            topic_id = validate_text(
                topic_id,
                "Associated topic ID"
            )

            if topic_id not in seen_ids:

                validated_ids.append(topic_id)

                seen_ids.add(topic_id)

        return validated_ids

    # Update outcome code

    def update_outcome_code(self, new_code):

        self.outcome_code = validate_text(
            new_code,
            "Outcome code"
        )

        self.is_verified = False

    # Update outcome description

    def update_description(self, new_description):

        self.description = validate_text(
            new_description,
            "Outcome description"
        )

        self.is_verified = False

    # Update outcome number

    def update_outcome_number(self, new_number):

        validate_positive_integer(
            new_number,
            "Outcome number"
        )

        self.outcome_number = new_number

        self.is_verified = False

    # Update cognitive level

    def update_cognitive_level(self, new_level):

        self.cognitive_level = (
            self.validate_cognitive_level(
                new_level
            )
        )

        self.is_verified = False

    # Replace associated topics

    def update_associated_topics(self, topic_ids):

        self.associated_topic_ids = (
            self.validate_topic_ids(topic_ids)
        )

        self.is_verified = False

    # Associate a new topic

    def add_topic(self, topic_id):

        self.update_associated_topics(
            self.associated_topic_ids + [topic_id]
        )

    # Remove associated topic

    def remove_topic(self, topic_id):

        topic_id = validate_text(
            topic_id,
            "Associated topic ID"
        )

        updated_topics = [
            item
            for item in self.associated_topic_ids
            if item != topic_id
        ]

        self.update_associated_topics(
            updated_topics
        )

    # Check whether a topic is associated

    def has_topic(self, topic_id):

        topic_id = validate_text(
            topic_id,
            "Topic ID"
        )

        return topic_id in self.associated_topic_ids

    # Count associated topics

    def get_topic_count(self):

        return len(self.associated_topic_ids)

    # Update source document references

    def update_source(
        self,
        document_id,
        page_start=None,
        page_end=None
    ):

        (
            self.source_document_id,
            self.source_page_start,
            self.source_page_end
        ) = SyllabusUnit.validate_source(
            document_id,
            page_start,
            page_end
        )

        self.is_verified = False

    # Mark outcome as verified

    def mark_verified(self):

        self.is_verified = True

    # Remove verification status

    def mark_unverified(self):

        self.is_verified = False

    # Convert outcome into dictionary

    def to_dict(self):

        return {
            "outcome_id": self.outcome_id,
            "course_id": self.course_id,
            "outcome_code": self.outcome_code,
            "description": self.description,
            "outcome_number": self.outcome_number,
            "cognitive_level": self.cognitive_level,
            "associated_topic_ids": (
                self.associated_topic_ids.copy()
            ),
            "source_document_id": self.source_document_id,
            "source_page_start": self.source_page_start,
            "source_page_end": self.source_page_end,
            "is_verified": self.is_verified
        }