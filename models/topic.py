# Uni Director - Topic Data Model

from dataclasses import dataclass, field
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer
)

from models.syllabus_unit import SyllabusUnit


@dataclass
class Topic:

    unit_id: str
    title: str
    topic_number: int

    description: str = ""

    parent_topic_id: str | None = None

    keywords: list[str] = field(default_factory=list)

    prerequisite_topic_ids: list[str] = field(
        default_factory=list
    )

    source_document_id: str | None = None
    source_page_start: int | None = None
    source_page_end: int | None = None

    is_verified: bool = False

    topic_id: str = ""

    def __post_init__(self):

        # Validate syllabus unit reference

        self.unit_id = validate_text(
            self.unit_id,
            "Unit ID"
        )

        # Validate topic title

        self.title = validate_text(
            self.title,
            "Topic title"
        )

        # Validate topic number

        validate_positive_integer(
            self.topic_number,
            "Topic number"
        )

        # Validate description

        if not isinstance(self.description, str):

            raise ValueError(
                "Topic description must be text."
            )

        self.description = self.description.strip()

        # Generate unique topic ID

        if self.topic_id == "":

            self.topic_id = str(uuid4())

        else:

            self.topic_id = validate_text(
                self.topic_id,
                "Topic ID"
            )

        # Validate parent topic

        self.parent_topic_id = self.validate_parent(
            self.parent_topic_id
        )

        # Validate keywords

        self.keywords = self.validate_keywords(
            self.keywords
        )

        # Validate prerequisite topics

        self.prerequisite_topic_ids = (
            self.validate_prerequisites(
                self.prerequisite_topic_ids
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

    # Validate parent topic

    def validate_parent(self, parent_id):

        if parent_id is None:

            return None

        parent_id = validate_text(
            parent_id,
            "Parent topic ID"
        )

        if parent_id == self.topic_id:

            raise ValueError(
                "A topic cannot be its own parent."
            )

        return parent_id

    # Validate keywords

    @staticmethod
    def validate_keywords(keywords):

        if not isinstance(keywords, list):

            raise ValueError(
                "Keywords must be a list."
            )

        validated_keywords = []

        seen_keywords = set()

        for keyword in keywords:

            keyword = validate_text(
                keyword,
                "Keyword"
            )

            normalized_keyword = keyword.casefold()

            if normalized_keyword not in seen_keywords:

                validated_keywords.append(keyword)

                seen_keywords.add(normalized_keyword)

        return validated_keywords

    # Validate prerequisite topic IDs

    def validate_prerequisites(self, prerequisites):

        if not isinstance(prerequisites, list):

            raise ValueError(
                "Prerequisites must be a list."
            )

        validated_prerequisites = []

        for prerequisite in prerequisites:

            prerequisite = validate_text(
                prerequisite,
                "Prerequisite topic ID"
            )

            if prerequisite == self.topic_id:

                raise ValueError(
                    "A topic cannot be its own prerequisite."
                )

            if prerequisite not in validated_prerequisites:

                validated_prerequisites.append(
                    prerequisite
                )

        return validated_prerequisites

    # Check whether topic is a subtopic

    def is_subtopic(self):

        return self.parent_topic_id is not None

    # Update topic title

    def update_title(self, new_title):

        self.title = validate_text(
            new_title,
            "Topic title"
        )

        self.is_verified = False

    # Update description

    def update_description(self, new_description):

        if not isinstance(new_description, str):

            raise ValueError(
                "Topic description must be text."
            )

        self.description = new_description.strip()

        self.is_verified = False

    # Update topic number

    def update_topic_number(self, new_number):

        validate_positive_integer(
            new_number,
            "Topic number"
        )

        self.topic_number = new_number

        self.is_verified = False

    # Update parent topic

    def update_parent_topic(self, parent_id):

        self.parent_topic_id = self.validate_parent(
            parent_id
        )

        self.is_verified = False

    # Replace keywords

    def update_keywords(self, new_keywords):

        self.keywords = self.validate_keywords(
            new_keywords
        )

        self.is_verified = False

    # Add a keyword

    def add_keyword(self, keyword):

        self.update_keywords(
            self.keywords + [keyword]
        )

    # Remove a keyword

    def remove_keyword(self, keyword):

        keyword = validate_text(
            keyword,
            "Keyword"
        ).casefold()

        updated_keywords = [
            item for item in self.keywords
            if item.casefold() != keyword
        ]

        self.update_keywords(updated_keywords)

    # Replace prerequisite topics

    def update_prerequisites(self, prerequisites):

        self.prerequisite_topic_ids = (
            self.validate_prerequisites(prerequisites)
        )

        self.is_verified = False

    # Add prerequisite topic

    def add_prerequisite(self, topic_id):

        self.update_prerequisites(
            self.prerequisite_topic_ids + [topic_id]
        )

    # Remove prerequisite topic

    def remove_prerequisite(self, topic_id):

        topic_id = validate_text(
            topic_id,
            "Prerequisite topic ID"
        )

        updated_prerequisites = [
            item for item in self.prerequisite_topic_ids
            if item != topic_id
        ]

        self.update_prerequisites(
            updated_prerequisites
        )

    # Update source information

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

    # Mark topic as verified

    def mark_verified(self):

        self.is_verified = True

    # Remove verification status

    def mark_unverified(self):

        self.is_verified = False

    # Convert topic into dictionary

    def to_dict(self):

        return {
            "topic_id": self.topic_id,
            "unit_id": self.unit_id,
            "title": self.title,
            "topic_number": self.topic_number,
            "description": self.description,
            "parent_topic_id": self.parent_topic_id,
            "keywords": self.keywords.copy(),
            "prerequisite_topic_ids": (
                self.prerequisite_topic_ids.copy()
            ),
            "source_document_id": self.source_document_id,
            "source_page_start": self.source_page_start,
            "source_page_end": self.source_page_end,
            "is_verified": self.is_verified
        }