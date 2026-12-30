# Uni Director - Cumulative CGPA Calculation Engine

from core.validators import (
    validate_non_empty_list,
    validate_non_negative,
    validate_positive
)


def calculate_cgpa(semesters):

    validate_non_empty_list(semesters, "Semesters")

    total_credit_points = 0
    total_credits = 0

    for semester in semesters:

        gpa = semester["gpa"]
        credits = semester["credits"]

        # Validate semester details
        validate_non_negative(gpa, "Semester GPA")

        validate_positive(credits, "Semester credits")

        # Calculate cumulative credit points
        total_credit_points += gpa * credits

        total_credits += credits

    # Calculate cumulative CGPA
    cgpa = total_credit_points / total_credits

    return {
        "total_semesters": len(semesters),
        "total_credits": total_credits,
        "total_credit_points": total_credit_points,
        "cgpa": cgpa
    }