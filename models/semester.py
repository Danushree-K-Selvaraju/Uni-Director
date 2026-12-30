# Uni Director - Semester Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer,
    validate_non_negative,
    validate_grade_points
)


@dataclass
class Semester:

    profile_id: str
    semester_number: int

    academic_year: str = ""
    status: str = "upcoming"

    reported_gpa: float | None = None

    semester_id: str = ""

    def __post_init__(self):

        # Validate academic profile reference

        self.profile_id = validate_text(
            self.profile_id,
            "Academic profile ID"
        )

        # Validate semester number

        validate_positive_integer(
            self.semester_number,
            "Semester number"
        )

        # Validate optional academic year

        if not isinstance(self.academic_year, str):

            raise ValueError("Academic year must be text.")

        self.academic_year = self.academic_year.strip()

        # Validate semester status

        self.status = self.validate_status(self.status)

        # Validate reported GPA if available

        if self.reported_gpa is not None:

            validate_non_negative(
                self.reported_gpa,
                "Reported semester GPA"
            )

        # Generate semester ID

        if self.semester_id == "":

            self.semester_id = str(uuid4())

        else:

            self.semester_id = validate_text(
                self.semester_id,
                "Semester ID"
            )

    # Validate semester status

    @staticmethod
    def validate_status(status):

        status = validate_text(
            status,
            "Semester status"
        ).lower()

        allowed_statuses = {
            "upcoming",
            "in_progress",
            "completed",
            "on_hold"
        }

        if status not in allowed_statuses:

            raise ValueError("Invalid semester status.")

        return status

    # Update semester status

    def update_status(self, new_status):

        self.status = self.validate_status(new_status)

    # Record officially reported GPA

    def record_gpa(self, gpa, maximum_grade_point):

        validate_grade_points(
            gpa,
            maximum_grade_point
        )

        self.reported_gpa = gpa

    # Convert semester object into dictionary

    def to_dict(self):

        return {
            "semester_id": self.semester_id,
            "profile_id": self.profile_id,
            "semester_number": self.semester_number,
            "academic_year": self.academic_year,
            "status": self.status,
            "reported_gpa": self.reported_gpa
        }