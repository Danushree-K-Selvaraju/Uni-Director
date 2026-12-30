# Uni Director - Configurable Grading Engine

from core.validators import (
    validate_text,
    validate_positive,
    validate_non_empty_list,
    validate_grade_points
)


# Create grading configuration

def create_grade_system(
    university_name,
    regulation,
    maximum_grade_point,
    grades
):

    # Validate university details
    university_name = validate_text(
        university_name,
        "University name"
    )

    regulation = validate_text(
        regulation,
        "Academic regulation"
    )

    # Validate grading scale
    validate_positive(
        maximum_grade_point,
        "Maximum grade point"
    )

    validate_non_empty_list(
        grades,
        "Grade categories"
    )

    grade_mapping = {}

    for grade in grades:

        letter = validate_text(
            grade["letter"],
            "Letter grade"
        ).upper()

        points = grade["points"]

        # Prevent duplicate grades
        if letter in grade_mapping:

            raise ValueError(
                f"Duplicate grade: {letter}"
            )

        # Validate grade points
        validate_grade_points(
            points,
            maximum_grade_point
        )

        grade_mapping[letter] = points

    # Ensure maximum grade exists
    if maximum_grade_point not in grade_mapping.values():

        raise ValueError(
            "At least one grade must have the maximum grade point."
        )

    return {
        "university_name": university_name,
        "regulation": regulation,
        "maximum_grade_point": maximum_grade_point,
        "grades": grade_mapping
    }


# Convert letter grade to grade points

def get_grade_points(letter_grade, grade_system):

    letter_grade = validate_text(
        letter_grade,
        "Letter grade"
    ).upper()

    grades = grade_system["grades"]

    if letter_grade not in grades:

        raise ValueError(
            f"Unknown letter grade: {letter_grade}"
        )

    return grades[letter_grade]


# Retrieve available letter grades

def get_available_grades(grade_system):

    return list(grade_system["grades"].keys())