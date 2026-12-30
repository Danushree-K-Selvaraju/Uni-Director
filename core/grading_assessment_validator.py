# Uni Director - Grading and Assessment Validator

import math

from core.academic_validator import build_lookup

from core.validators import (
    validate_positive,
    validate_percentage,
    validate_grade_points,
    validate_range
)


# Validate grading system ownership

def validate_grading_system_relationship(
    grading_system,
    university_lookup,
    programme_lookup
):

    if grading_system.university_id not in university_lookup:

        raise ValueError(
            "Grading system references a nonexistent university."
        )

    university = university_lookup[
        grading_system.university_id
    ]

    if (
        grading_system.university_name.strip().casefold()
        != university.name.strip().casefold()
    ):

        raise ValueError(
            "Grading system university name does not match."
        )

    # Programme-specific grading configuration

    if grading_system.programme_id is not None:

        if grading_system.programme_id not in programme_lookup:

            raise ValueError(
                "Grading system references a nonexistent programme."
            )

        programme = programme_lookup[
            grading_system.programme_id
        ]

        if programme.university_id != grading_system.university_id:

            raise ValueError(
                "Grading system and programme belong "
                "to different universities."
            )

        if (
            programme.regulation.strip().casefold()
            != grading_system.regulation.strip().casefold()
        ):

            raise ValueError(
                "Grading system regulation does not match "
                "programme regulation."
            )

    # Revalidate grading configuration

    grading_system.to_engine_dict()

    return True


# Validate grading system compatibility with a profile

def validate_profile_grading_system(
    profile,
    programme,
    grading_system
):

    if profile.programme_id != programme.programme_id:

        raise ValueError(
            "Academic profile does not belong to this programme."
        )

    if programme.university_id != grading_system.university_id:

        raise ValueError(
            "Grading system belongs to a different university."
        )

    if grading_system.programme_id is not None:

        if grading_system.programme_id != programme.programme_id:

            raise ValueError(
                "Grading system belongs to a different programme."
            )

    if (
        programme.regulation.strip().casefold()
        != grading_system.regulation.strip().casefold()
    ):

        raise ValueError(
            "Academic regulation mismatch."
        )

    validate_positive(
        profile.maximum_grade_point,
        "Profile maximum grade point"
    )

    validate_positive(
        grading_system.maximum_grade_point,
        "Grading system maximum grade point"
    )

    if not math.isclose(
        profile.maximum_grade_point,
        grading_system.maximum_grade_point,
        rel_tol=0,
        abs_tol=1e-9
    ):

        raise ValueError(
            "Profile and grading system use different grading scales."
        )

    if profile.target_cgpa is not None:

        validate_grade_points(
            profile.target_cgpa,
            grading_system.maximum_grade_point
        )

    return True


# Validate recorded course grades

def validate_course_grade(course, grading_system):

    if course.grade_points is not None:

        validate_grade_points(
            course.grade_points,
            grading_system.maximum_grade_point
        )

    # Validate recorded letter grade

    if course.letter_grade is not None:

        expected_points = grading_system.convert_grade(
            course.letter_grade
        )

        if course.grade_points is None:

            raise ValueError(
                "Letter grade exists but grade points are missing."
            )

        if not math.isclose(
            expected_points,
            course.grade_points,
            rel_tol=0,
            abs_tol=1e-9
        ):

            raise ValueError(
                f"Letter grade and grade points do not match "
                f"for course '{course.course_name}'."
            )

    return True


# Validate assessment ownership and recorded values

def validate_assessment_relationship(
    assessment,
    course_lookup
):

    if assessment.course_id not in course_lookup:

        raise ValueError(
            f"Assessment '{assessment.name}' "
            "references a nonexistent course."
        )

    assessment.validate_status(
        assessment.status
    )

    if assessment.maximum_marks is not None:

        validate_positive(
            assessment.maximum_marks,
            "Maximum marks"
        )

    if assessment.weightage is not None:

        validate_percentage(
            assessment.weightage,
            "Assessment weightage"
        )

    if assessment.obtained_marks is not None:

        if assessment.maximum_marks is None:

            raise ValueError(
                "Maximum marks are required for recorded marks."
            )

        validate_range(
            assessment.obtained_marks,
            0,
            assessment.maximum_marks,
            "Obtained marks"
        )

        if assessment.status != "graded":

            raise ValueError(
                "Assessments with recorded marks must be graded."
            )

    elif assessment.status == "graded":

        raise ValueError(
            "Graded assessments must contain obtained marks."
        )

    return True


# Analyse assessment structure for one course

def analyse_assessment_structure(
    course,
    assessments
):

    assessment_lookup = build_lookup(
        assessments,
        "assessment_id"
    )

    course_lookup = {
        course.course_id: course
    }

    known_weightage = 0

    unknown_weightage_count = 0

    unknown_maximum_marks_count = 0

    completed_count = 0

    upcoming_count = 0

    awaiting_results_count = 0

    cancelled_count = 0

    active_count = 0

    warnings = []

    for assessment in assessment_lookup.values():

        validate_assessment_relationship(
            assessment,
            course_lookup
        )

        # Cancelled assessments are not automatically redistributed

        if assessment.status == "cancelled":

            cancelled_count += 1

            continue

        active_count += 1

        if assessment.weightage is None:

            unknown_weightage_count += 1

        else:

            known_weightage += assessment.weightage

        if assessment.maximum_marks is None:

            unknown_maximum_marks_count += 1

        if assessment.status == "graded":

            completed_count += 1

        elif assessment.status == "upcoming":

            upcoming_count += 1

        elif assessment.status == "awaiting_results":

            awaiting_results_count += 1

    # Reject excessive weightage

    if known_weightage > 100 + 1e-6:

        raise ValueError(
            "Total active assessment weightage exceeds 100%."
        )

    # Check incomplete information

    if active_count == 0:

        warnings.append(
            "No active assessments are available."
        )

    if unknown_weightage_count > 0:

        warnings.append(
            "Some assessment weightages are unknown."
        )

    if unknown_maximum_marks_count > 0:

        warnings.append(
            "Some maximum marks are unknown."
        )

    if cancelled_count > 0:

        warnings.append(
            "Cancelled assessments require weightage review."
        )

    if awaiting_results_count > 0:

        warnings.append(
            "Some assessments are awaiting results."
        )

    # Check whether total weightage equals 100%

    weightage_complete = (
        unknown_weightage_count == 0
        and math.isclose(
            known_weightage,
            100,
            rel_tol=0,
            abs_tol=1e-6
        )
    )

    if not weightage_complete:

        warnings.append(
            "Assessment weightage structure is incomplete."
        )

    # Determine prediction readiness

    prediction_ready = (
        active_count > 0
        and weightage_complete
        and unknown_maximum_marks_count == 0
        and cancelled_count == 0
        and awaiting_results_count == 0
    )

    return {
        "course_id": course.course_id,
        "total_assessments": len(assessments),
        "active_assessments": active_count,
        "known_weightage": known_weightage,
        "unknown_weightage_count": unknown_weightage_count,
        "unknown_maximum_marks_count": (
            unknown_maximum_marks_count
        ),
        "completed_count": completed_count,
        "upcoming_count": upcoming_count,
        "awaiting_results_count": awaiting_results_count,
        "cancelled_count": cancelled_count,
        "weightage_complete": weightage_complete,
        "prediction_ready": prediction_ready,
        "warnings": warnings
    }


# Prepare validated data for the marks predictor

def prepare_prediction_data(course, assessments):

    summary = analyse_assessment_structure(
        course,
        assessments
    )

    if not summary["prediction_ready"]:

        raise ValueError(
            "Course is not ready for marks prediction. "
            + " ".join(summary["warnings"])
        )

    prediction_data = []

    for assessment in assessments:

        prediction_data.append(
            assessment.to_prediction_dict()
        )

    return prediction_data


# Validate all grading systems and assessment ownership

def validate_grading_assessment_structure(
    universities,
    programmes,
    grading_systems,
    courses,
    assessments
):

    university_lookup = build_lookup(
        universities,
        "university_id"
    )

    programme_lookup = build_lookup(
        programmes,
        "programme_id"
    )

    grading_lookup = build_lookup(
        grading_systems,
        "grading_system_id"
    )

    course_lookup = build_lookup(
        courses,
        "course_id"
    )

    assessment_lookup = build_lookup(
        assessments,
        "assessment_id"
    )

    # Validate grading systems

    for grading_system in grading_systems:

        validate_grading_system_relationship(
            grading_system,
            university_lookup,
            programme_lookup
        )

    # Group assessments by course

    assessment_groups = {
        course.course_id: []
        for course in courses
    }

    for assessment in assessments:

        validate_assessment_relationship(
            assessment,
            course_lookup
        )

        assessment_groups[
            assessment.course_id
        ].append(assessment)

    # Analyse every course

    course_summaries = []

    for course in courses:

        summary = analyse_assessment_structure(
            course,
            assessment_groups[course.course_id]
        )

        course_summaries.append(summary)

    prediction_ready_courses = sum(
        1 for summary in course_summaries
        if summary["prediction_ready"]
    )

    return {
        "is_valid": True,
        "total_grading_systems": len(grading_lookup),
        "total_assessments": len(assessment_lookup),
        "total_courses": len(course_lookup),
        "prediction_ready_courses": (
            prediction_ready_courses
        ),
        "course_summaries": course_summaries
    }