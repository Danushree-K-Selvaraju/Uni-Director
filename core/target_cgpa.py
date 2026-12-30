# Uni Director - Target CGPA Prediction Engine

import math

from core.validators import (
    validate_non_negative,
    validate_positive,
    validate_grade_points
)


def calculate_required_gpa(
    current_cgpa,
    completed_credits,
    remaining_credits,
    target_cgpa,
    maximum_grade_point
):

    # Validate grading scale
    validate_positive(
        maximum_grade_point,
        "Maximum grade point"
    )

    # Validate CGPA values
    validate_grade_points(
        current_cgpa,
        maximum_grade_point
    )

    validate_grade_points(
        target_cgpa,
        maximum_grade_point
    )

    # Validate credits
    validate_non_negative(
        completed_credits,
        "Completed credits"
    )

    validate_positive(
        remaining_credits,
        "Remaining credits"
    )

    # Validate academic consistency
    if completed_credits == 0 and current_cgpa != 0:

        raise ValueError(
            "Current CGPA must be zero when no credits are completed."
        )

    # Calculate total credits
    total_credits = completed_credits + remaining_credits

    # Calculate earned credit points
    earned_points = current_cgpa * completed_credits

    # Calculate required future GPA
    required_gpa = (
        target_cgpa * total_credits - earned_points
    ) / remaining_credits

    # Calculate maximum achievable CGPA
    maximum_achievable_cgpa = (
        earned_points
        + maximum_grade_point * remaining_credits
    ) / total_credits

    # Determine feasibility
    if math.isclose(
        required_gpa,
        maximum_grade_point,
        rel_tol=0,
        abs_tol=1e-9
    ):

        status = "Maximum GPA required"

    elif required_gpa > maximum_grade_point:

        status = "Mathematically impossible"

    elif required_gpa <= 0:

        status = "Target already secured"

    else:

        status = "Mathematically achievable"

    return {
        "current_cgpa": current_cgpa,
        "target_cgpa": target_cgpa,
        "total_credits": total_credits,
        "completed_credits": completed_credits,
        "remaining_credits": remaining_credits,
        "required_gpa": max(0, required_gpa),
        "maximum_achievable_cgpa": maximum_achievable_cgpa,
        "status": status
    }