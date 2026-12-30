# Uni Director - Semester GPA Calculation Engine

from core.validators import (
    validate_non_empty_list,
    validate_non_negative,
    validate_positive
)


def calculate_gpa(subjects):

    validate_non_empty_list(subjects, "Subjects")

    total_credit_points = 0
    total_credits = 0

    for subject in subjects:

        credits = subject["credits"]
        grade_points = subject["grade_points"]

        # Validate academic data
        validate_non_negative(credits, "Subject credits")

        validate_non_negative(grade_points, "Grade points")

        # Calculate credit points
        total_credit_points += credits * grade_points

        total_credits += credits

    validate_positive(total_credits, "Total credits")

    # Calculate semester GPA
    gpa = total_credit_points / total_credits

    return {
        "total_credits": total_credits,
        "total_credit_points": total_credit_points,
        "gpa": gpa
    }