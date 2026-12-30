# Uni Director - Assessment Data Model

from dataclasses import dataclass
from uuid import uuid4
from datetime import date

from core.validators import (
    validate_text,
    validate_positive,
    validate_percentage,
    validate_range
)


@dataclass
class Assessment:

    course_id: str
    name: str

    maximum_marks: float | None = None
    weightage: float | None = None
    obtained_marks: float | None = None

    assessment_type: str = ""
    scheduled_date: date | None = None

    status: str = "upcoming"

    assessment_id: str = ""

    def __post_init__(self):

        # Validate course reference

        self.course_id = validate_text(
            self.course_id,
            "Course ID"
        )

        # Validate assessment name

        self.name = validate_text(
            self.name,
            "Assessment name"
        )

        # Validate maximum marks

        if self.maximum_marks is not None:

            validate_positive(
                self.maximum_marks,
                "Maximum marks"
            )

        # Validate weightage

        if self.weightage is not None:

            validate_percentage(
                self.weightage,
                "Assessment weightage"
            )

        # Validate assessment type

        if not isinstance(self.assessment_type, str):

            raise ValueError(
                "Assessment type must be text."
            )

        self.assessment_type = self.assessment_type.strip()

        # Validate scheduled date

        if self.scheduled_date is not None:

            if type(self.scheduled_date) is not date:

                raise ValueError(
                    "Scheduled date must be a date object."
                )

        # Validate assessment status

        self.status = self.validate_status(self.status)

        # Validate obtained marks

        if self.obtained_marks is not None:

            if self.maximum_marks is None:

                raise ValueError(
                    "Maximum marks must be known before recording marks."
                )

            validate_range(
                self.obtained_marks,
                0,
                self.maximum_marks,
                "Obtained marks"
            )

            if self.status == "cancelled":

                raise ValueError(
                    "Cancelled assessments cannot contain obtained marks."
                )

            self.status = "graded"

        elif self.status == "graded":

            raise ValueError(
                "Graded assessments must contain obtained marks."
            )

        # Generate unique assessment ID

        if self.assessment_id == "":

            self.assessment_id = str(uuid4())

        else:

            self.assessment_id = validate_text(
                self.assessment_id,
                "Assessment ID"
            )

    # Validate assessment status

    @staticmethod
    def validate_status(status):

        status = validate_text(
            status,
            "Assessment status"
        ).lower()

        allowed_statuses = {
            "upcoming",
            "awaiting_results",
            "graded",
            "cancelled"
        }

        if status not in allowed_statuses:

            raise ValueError(
                "Invalid assessment status."
            )

        return status

    # Update assessment status

    def update_status(self, new_status):

        new_status = self.validate_status(new_status)

        if (
            new_status == "graded"
            and self.obtained_marks is None
        ):

            raise ValueError(
                "Record obtained marks before marking as graded."
            )

        if (
            new_status != "graded"
            and self.obtained_marks is not None
        ):

            raise ValueError(
                "Clear recorded marks before changing the status."
            )

        self.status = new_status

    # Update maximum marks

    def update_maximum_marks(self, new_maximum):

        validate_positive(
            new_maximum,
            "Maximum marks"
        )

        if self.obtained_marks is not None:

            validate_range(
                self.obtained_marks,
                0,
                new_maximum,
                "Obtained marks"
            )

        self.maximum_marks = new_maximum

    # Update assessment weightage

    def update_weightage(self, new_weightage):

        if new_weightage is not None:

            validate_percentage(
                new_weightage,
                "Assessment weightage"
            )

        self.weightage = new_weightage

    # Update scheduled date

    def update_scheduled_date(self, new_date):

        if new_date is not None:

            if type(new_date) is not date:

                raise ValueError(
                    "Scheduled date must be a date object."
                )

        self.scheduled_date = new_date

    # Record obtained marks

    def record_marks(self, marks):

        if self.status == "cancelled":

            raise ValueError(
                "Cannot record marks for a cancelled assessment."
            )

        if self.maximum_marks is None:

            raise ValueError(
                "Maximum marks must be known before recording marks."
            )

        validate_range(
            marks,
            0,
            self.maximum_marks,
            "Obtained marks"
        )

        self.obtained_marks = marks

        self.status = "graded"

    # Remove recorded marks

    def clear_marks(self):

        if self.status == "cancelled":

            raise ValueError(
                "Assessment is cancelled."
            )

        self.obtained_marks = None

        self.status = "awaiting_results"

    # Calculate assessment percentage

    def calculate_percentage(self):

        if (
            self.obtained_marks is None
            or self.maximum_marks is None
        ):

            return None

        return (
            self.obtained_marks / self.maximum_marks
        ) * 100

    # Calculate contribution to final course percentage

    def calculate_weighted_marks(self):

        if (
            self.obtained_marks is None
            or self.maximum_marks is None
            or self.weightage is None
        ):

            return None

        return (
            self.obtained_marks / self.maximum_marks
        ) * self.weightage

    # Prepare assessment for marks prediction engine

    def to_prediction_dict(self):

        if self.status == "cancelled":

            raise ValueError(
                "Cancelled assessment cannot be used for prediction."
            )

        if self.maximum_marks is None:

            raise ValueError(
                "Maximum marks are unknown."
            )

        if self.weightage is None:

            raise ValueError(
                "Assessment weightage is unknown."
            )

        return {
            "name": self.name,
            "maximum_marks": self.maximum_marks,
            "weightage": self.weightage,
            "obtained_marks": self.obtained_marks
        }

    # Convert assessment into dictionary

    def to_dict(self):

        return {
            "assessment_id": self.assessment_id,
            "course_id": self.course_id,
            "name": self.name,
            "maximum_marks": self.maximum_marks,
            "weightage": self.weightage,
            "obtained_marks": self.obtained_marks,
            "assessment_type": self.assessment_type,
            "scheduled_date": (
                self.scheduled_date.isoformat()
                if self.scheduled_date is not None
                else None
            ),
            "status": self.status
        }