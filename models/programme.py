# Uni Director - Academic Programme Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer,
    validate_positive
)


@dataclass
class Programme:

    university_id: str
    degree: str
    specialization: str
    regulation: str
    total_semesters: int
    total_credits: float | None = None
    programme_id: str = ""

    def __post_init__(self):

        # Validate university reference

        self.university_id = validate_text(
            self.university_id,
            "University ID"
        )

        # Validate programme details

        self.degree = validate_text(
            self.degree,
            "Degree"
        )

        self.specialization = validate_text(
            self.specialization,
            "Specialization"
        )

        self.regulation = validate_text(
            self.regulation,
            "Academic regulation"
        )

        # Validate academic duration

        validate_positive_integer(
            self.total_semesters,
            "Total semesters"
        )

        # Validate credits if available

        if self.total_credits is not None:

            validate_positive(
                self.total_credits,
                "Total programme credits"
            )

        # Generate programme ID

        if self.programme_id == "":

            self.programme_id = str(uuid4())

        else:

            self.programme_id = validate_text(
                self.programme_id,
                "Programme ID"
            )

    def to_dict(self):

        return {
            "programme_id": self.programme_id,
            "university_id": self.university_id,
            "degree": self.degree,
            "specialization": self.specialization,
            "regulation": self.regulation,
            "total_semesters": self.total_semesters,
            "total_credits": self.total_credits
        }