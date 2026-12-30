# Uni Director - Course Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import (
    validate_text,
    validate_non_negative,
    validate_grade_points
)

from core.grade_system import get_grade_points


@dataclass
class Course:

    semester_id: str
    course_name: str

    course_code: str = ""
    credits: float | None = None

    category: str = ""
    status: str = "upcoming"

    letter_grade: str | None = None
    grade_points: float | None = None

    include_in_gpa: bool | None = None

    course_id: str = ""

    def __post_init__(self):

        # Validate semester reference

        self.semester_id = validate_text(
            self.semester_id,
            "Semester ID"
        )

        # Validate course name

        self.course_name = validate_text(
            self.course_name,
            "Course name"
        )

        # Validate optional course code

        if not isinstance(self.course_code, str):

            raise ValueError("Course code must be text.")

        self.course_code = self.course_code.strip()

        # Validate optional course category

        if not isinstance(self.category, str):

            raise ValueError("Course category must be text.")

        self.category = self.category.strip()

        # Validate credits if available

        if self.credits is not None:

            validate_non_negative(
                self.credits,
                "Course credits"
            )

        # Validate course status

        self.status = self.validate_status(self.status)

        # Validate letter grade if available

        if self.letter_grade is not None:

            self.letter_grade = validate_text(
                self.letter_grade,
                "Letter grade"
            ).upper()

        # Validate grade points if available

        if self.grade_points is not None:

            validate_non_negative(
                self.grade_points,
                "Grade points"
            )

        # Validate GPA inclusion

        if (
            self.include_in_gpa is not None
            and not isinstance(self.include_in_gpa, bool)
        ):

            raise ValueError(
                "GPA inclusion must be True, False or None."
            )

        # Generate course ID

        if self.course_id == "":

            self.course_id = str(uuid4())

        else:

            self.course_id = validate_text(
                self.course_id,
                "Course ID"
            )

    # Validate course status

    @staticmethod
    def validate_status(status):

        status = validate_text(
            status,
            "Course status"
        ).lower()

        allowed_statuses = {
            "upcoming",
            "in_progress",
            "completed",
            "withdrawn"
        }

        if status not in allowed_statuses:

            raise ValueError("Invalid course status.")

        return status

    # Update course status

    def update_status(self, new_status):

        self.status = self.validate_status(new_status)

    # Update course credits

    def update_credits(self, new_credits):

        if new_credits is not None:

            validate_non_negative(
                new_credits,
                "Course credits"
            )

        self.credits = new_credits

    # Record numerical grade points

    def record_grade_points(
        self,
        points,
        maximum_grade_point
    ):

        validate_grade_points(
            points,
            maximum_grade_point
        )

        self.grade_points = points

        # Remove previous letter grade to avoid inconsistency

        self.letter_grade = None

    # Record letter grade using grading configuration

    def record_letter_grade(
        self,
        letter,
        grade_system
    ):

        letter = validate_text(
            letter,
            "Letter grade"
        ).upper()

        points = get_grade_points(
            letter,
            grade_system
        )

        self.letter_grade = letter

        self.grade_points = points

    # Update GPA inclusion

    def update_gpa_inclusion(self, include):

        if include is not None and not isinstance(include, bool):

            raise ValueError(
                "GPA inclusion must be True, False or None."
            )

        self.include_in_gpa = include

    # Remove recorded grade

    def clear_grade(self):

        self.letter_grade = None

        self.grade_points = None

    # Convert course object into dictionary

    def to_dict(self):

        return {
            "course_id": self.course_id,
            "semester_id": self.semester_id,
            "course_code": self.course_code,
            "course_name": self.course_name,
            "credits": self.credits,
            "category": self.category,
            "status": self.status,
            "letter_grade": self.letter_grade,
            "grade_points": self.grade_points,
            "include_in_gpa": self.include_in_gpa
        }