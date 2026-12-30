# Uni Director - Student Data Model

from dataclasses import dataclass
from uuid import uuid4

from core.validators import validate_text


@dataclass
class Student:

    full_name: str
    email: str = ""
    student_id: str = ""

    def __post_init__(self):

        # Validate student name

        self.full_name = validate_text(
            self.full_name,
            "Student name"
        )

        # Validate optional email address

        if not isinstance(self.email, str):
            raise ValueError("Email must be text.")

        self.email = self.email.strip()

        if self.email:

            if (
                self.email.count("@") != 1
                or any(char.isspace() for char in self.email)
            ):
                raise ValueError("Invalid email address.")

            local_part, domain = self.email.split("@")

            if not local_part or not domain:
                raise ValueError("Invalid email address.")

        # Generate unique student ID

        if self.student_id == "":

            self.student_id = str(uuid4())

        else:

            self.student_id = validate_text(
                self.student_id,
                "Student ID"
            )

    def to_dict(self):

        return {
            "student_id": self.student_id,
            "full_name": self.full_name,
            "email": self.email
        }
    