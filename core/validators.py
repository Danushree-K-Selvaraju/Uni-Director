# Uni Director - Shared Validation Module

import math


# 1. Validate numerical values

def validate_number(value, field_name):

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} must be a number.")

    if not math.isfinite(value):
        raise ValueError(f"{field_name} must be a finite number.")

    return value


# 2. Validate non-negative numbers

def validate_non_negative(value, field_name):

    validate_number(value, field_name)

    if value < 0:
        raise ValueError(f"{field_name} cannot be negative.")

    return value


# 3. Validate positive numbers

def validate_positive(value, field_name):

    validate_number(value, field_name)

    if value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return value


# 4. Validate numerical range

def validate_range(value, minimum, maximum, field_name):

    validate_number(value, field_name)
    validate_number(minimum, "Minimum")
    validate_number(maximum, "Maximum")

    if minimum > maximum:
        raise ValueError("Invalid validation range.")

    if not minimum <= value <= maximum:

        raise ValueError(
            f"{field_name} must be between {minimum} and {maximum}."
        )

    return value


# 5. Validate percentages

def validate_percentage(value, field_name):

    return validate_range(
        value,
        0,
        100,
        field_name
    )


# 6. Validate text

def validate_text(value, field_name):

    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be text.")

    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


# 7. Validate non-empty lists

def validate_non_empty_list(value, field_name):

    if not isinstance(value, list):
        raise ValueError(f"{field_name} must be a list.")

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


# 8. Validate positive integers

def validate_positive_integer(value, field_name):

    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field_name} must be an integer.")

    if value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return value


# 9. Validate grade points

def validate_grade_points(value, maximum_grade_point):

    validate_positive(
        maximum_grade_point,
        "Maximum grade point"
    )

    return validate_range(
        value,
        0,
        maximum_grade_point,
        "Grade points"
    )