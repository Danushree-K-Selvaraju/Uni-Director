# Uni Director - Marks Prediction Engine

import math

from core.validators import (
    validate_non_empty_list,
    validate_percentage,
    validate_positive,
    validate_range,
    validate_text
)


def predict_marks(assessments, target_percentage):

    # Validate inputs
    validate_non_empty_list(assessments, "Assessments")

    validate_percentage(
        target_percentage,
        "Target percentage"
    )

    total_weightage = 0
    earned_weighted_marks = 0
    remaining_weightage = 0

    pending_assessments = []

    # Process assessments
    for assessment in assessments:

        name = validate_text(
            assessment["name"],
            "Assessment name"
        )

        maximum_marks = assessment["maximum_marks"]
        weightage = assessment["weightage"]
        obtained_marks = assessment["obtained_marks"]

        # Validate assessment details
        validate_positive(
            maximum_marks,
            f"Maximum marks for {name}"
        )

        validate_percentage(
            weightage,
            f"Weightage for {name}"
        )

        total_weightage += weightage

        # Check pending assessments
        if obtained_marks is None:

            remaining_weightage += weightage

            pending_assessments.append(assessment)

        else:

            validate_range(
                obtained_marks,
                0,
                maximum_marks,
                f"Obtained marks for {name}"
            )

            weighted_marks = (
                obtained_marks / maximum_marks
            ) * weightage

            earned_weighted_marks += weighted_marks

    # Validate combined assessment weightage
    if not math.isclose(
        total_weightage,
        100,
        rel_tol=0,
        abs_tol=1e-6
    ):

        raise ValueError(
            "Total assessment weightage must equal 100%."
        )

    # Calculate maximum achievable percentage
    maximum_achievable_percentage = (
        earned_weighted_marks + remaining_weightage
    )

    required_weighted_marks = (
        target_percentage - earned_weighted_marks
    )

    assessment_targets = []
    required_percentage = None

    # Determine feasibility
    if required_weighted_marks <= 1e-9:

        status = "Target already secured"
        required_percentage = 0

    elif (
        remaining_weightage == 0
        or required_weighted_marks > remaining_weightage + 1e-9
    ):

        status = "Mathematically impossible"

    else:

        status = "Mathematically achievable"

        required_percentage = (
            required_weighted_marks / remaining_weightage
        ) * 100

        required_percentage = min(
            100,
            required_percentage
        )

    # Calculate individual assessment targets
    if required_percentage is not None:

        for assessment in pending_assessments:

            if assessment["weightage"] == 0:
                continue

            required_marks = (
                required_percentage / 100
            ) * assessment["maximum_marks"]

            assessment_targets.append({
                "name": assessment["name"],
                "maximum_marks": assessment["maximum_marks"],
                "required_marks": required_marks
            })

    return {
        "target_percentage": target_percentage,
        "earned_weighted_marks": earned_weighted_marks,
        "remaining_weightage": remaining_weightage,
        "maximum_achievable_percentage": maximum_achievable_percentage,
        "required_percentage": required_percentage,
        "assessment_targets": assessment_targets,
        "status": status
    }
