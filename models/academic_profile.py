# Uni Director - Academic Profile Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_positive_integer,
    validate_positive,
    validate_grade_points
)


@dataclass
class AcademicProfile:

    student_id: str
    programme_id: str
    admission_year: int
    current_semester: int
    maximum_grade_point: float

    target_cgpa: float | None = None

    profile_id: str = ""

    def __post_init__(self):

        # Validate student reference

        self.student_id = validate_text(
            self.student_id,
            "Student ID"
        )

        # Validate programme reference

        self.programme_id = validate_text(
            self.programme_id,
            "Programme ID"
        )

        # Validate admission year

        validate_positive_integer(
            self.admission_year,
            "Admission year"
        )

        # Validate current semester

        validate_positive_integer(
            self.current_semester,
            "Current semester"
        )

        # Validate maximum grading scale

        validate_positive(
            self.maximum_grade_point,
            "Maximum grade point"
        )

        # Validate target CGPA if provided

        if self.target_cgpa is not None:

            validate_grade_points(
                self.target_cgpa,
                self.maximum_grade_point
            )

        # Generate unique profile ID

        if self.profile_id == "":

            self.profile_id = str(uuid4())

        else:

            self.profile_id = validate_text(
                self.profile_id,
                "Academic profile ID"
            )

    # Update the student's graduation goal

    def update_target_cgpa(self, new_target):

        if new_target is not None:

            validate_grade_points(
                new_target,
                self.maximum_grade_point
            )

        self.target_cgpa = new_target

    # Update the student's current semester

    def update_current_semester(
        self,
        new_semester,
        total_semesters
    ):

        validate_positive_integer(
            new_semester,
            "New semester"
        )

        validate_positive_integer(
            total_semesters,
            "Total semesters"
        )

        if new_semester > total_semesters:

            raise ValueError(
                "Current semester cannot exceed programme duration."
            )

        self.current_semester = new_semester

    # Convert academic profile into a dictionary

    def to_dict(self):

        return {
            "profile_id": self.profile_id,
            "student_id": self.student_id,
            "programme_id": self.programme_id,
            "admission_year": self.admission_year,
            "current_semester": self.current_semester,
            "maximum_grade_point": self.maximum_grade_point,
            "target_cgpa": self.target_cgpa
        }