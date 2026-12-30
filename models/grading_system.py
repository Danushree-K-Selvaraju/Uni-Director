# Uni Director - Grading Configuration Model

from dataclasses import dataclass
from uuid import uuid4
from copy import deepcopy

from core.validators import (
    validate_text,
    validate_positive
)

from core.grade_system import (
    create_grade_system,
    get_grade_points,
    get_available_grades
)


@dataclass
class GradingSystem:

    university_id: str
    university_name: str
    regulation: str
    maximum_grade_point: float
    grades: list

    programme_id: str | None = None

    source_reference: str = ""
    is_verified: bool = False

    grading_system_id: str = ""

    def __post_init__(self):

        # Validate university reference

        self.university_id = validate_text(
            self.university_id,
            "University ID"
        )

        # Validate university name

        self.university_name = validate_text(
            self.university_name,
            "University name"
        )

        # Validate optional programme reference

        if self.programme_id is not None:

            self.programme_id = validate_text(
                self.programme_id,
                "Programme ID"
            )

        # Validate academic regulation

        self.regulation = validate_text(
            self.regulation,
            "Academic regulation"
        )

        # Validate maximum grade point

        validate_positive(
            self.maximum_grade_point,
            "Maximum grade point"
        )

        # Validate optional source reference

        if not isinstance(self.source_reference, str):

            raise ValueError(
                "Source reference must be text."
            )

        self.source_reference = self.source_reference.strip()

        # Validate verification status

        if not isinstance(self.is_verified, bool):

            raise ValueError(
                "Verification status must be True or False."
            )

        # Validate grading configuration
        # using the existing grading engine

        configuration = create_grade_system(
            self.university_name,
            self.regulation,
            self.maximum_grade_point,
            self.grades
        )

        # Store normalized grade mappings

        self.grades = [
            {
                "letter": letter,
                "points": points
            }

            for letter, points
            in configuration["grades"].items()
        ]

        # Generate unique grading system ID

        if self.grading_system_id == "":

            self.grading_system_id = str(uuid4())

        else:

            self.grading_system_id = validate_text(
                self.grading_system_id,
                "Grading system ID"
            )

    # Convert model into existing engine format

    def to_engine_dict(self):

        return create_grade_system(
            self.university_name,
            self.regulation,
            self.maximum_grade_point,
            self.grades
        )

    # Convert letter grade into grade points

    def convert_grade(self, letter):

        return get_grade_points(
            letter,
            self.to_engine_dict()
        )

    # Retrieve all available letter grades

    def available_grades(self):

        return get_available_grades(
            self.to_engine_dict()
        )

    # Update the entire grading configuration

    def update_configuration(
        self,
        new_maximum_grade_point,
        new_grades
    ):

        # Validate new configuration before saving

        configuration = create_grade_system(
            self.university_name,
            self.regulation,
            new_maximum_grade_point,
            new_grades
        )

        # Save validated configuration

        self.maximum_grade_point = (
            configuration["maximum_grade_point"]
        )

        self.grades = [
            {
                "letter": letter,
                "points": points
            }

            for letter, points
            in configuration["grades"].items()
        ]

        # Previous verification is no longer valid

        self.is_verified = False

    # Update source reference

    def update_source_reference(self, source):

        self.source_reference = validate_text(
            source,
            "Source reference"
        )

        self.is_verified = False

    # Mark configuration as verified

    def mark_verified(self):

        if not self.source_reference:

            raise ValueError(
                "A source reference is required for verification."
            )

        # Revalidate configuration

        self.to_engine_dict()

        self.is_verified = True

    # Remove verification status

    def mark_unverified(self):

        self.is_verified = False

    # Convert grading configuration into dictionary

    def to_dict(self):

        return {
            "grading_system_id": self.grading_system_id,
            "university_id": self.university_id,
            "university_name": self.university_name,
            "programme_id": self.programme_id,
            "regulation": self.regulation,
            "maximum_grade_point": self.maximum_grade_point,
            "grades": deepcopy(self.grades),
            "source_reference": self.source_reference,
            "is_verified": self.is_verified
        }