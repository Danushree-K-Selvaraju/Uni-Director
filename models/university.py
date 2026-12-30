# Uni Director - University Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import validate_text


@dataclass
class University:

    name: str
    country: str
    campus: str = ""
    university_id: str = ""

    def __post_init__(self):

        # Validate university information

        self.name = validate_text(
            self.name,
            "University name"
        )

        self.country = validate_text(
            self.country,
            "Country"
        )

        if not isinstance(self.campus, str):
            raise ValueError("Campus must be text.")

        self.campus = self.campus.strip()

        # Generate a unique university ID

        if self.university_id == "":

            self.university_id = str(uuid4())

        else:

            self.university_id = validate_text(
                self.university_id,
                "University ID"
            )

    def to_dict(self):

        return {
            "university_id": self.university_id,
            "name": self.name,
            "country": self.country,
            "campus": self.campus
        }