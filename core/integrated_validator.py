# Uni Director - Integrated Academic Validator

from core.academic_validator import (
    build_lookup,
    validate_academic_structure
)

from core.grading_assessment_validator import (
    validate_profile_grading_system,
    validate_course_grade,
    validate_grading_assessment_structure
)

from core.syllabus_validator import (
    validate_syllabus_structure
)

from core.topic_graph import (
    validate_topic_graph
)

from core.validators import validate_grade_points


# Select a grading system for a programme

def select_grading_system(programme, grading_systems):

    programme_matches = []
    university_matches = []

    for grading_system in grading_systems:

        if grading_system.university_id != programme.university_id:
            continue

        if (
            grading_system.regulation.strip().casefold()
            != programme.regulation.strip().casefold()
        ):
            continue

        if grading_system.programme_id == programme.programme_id:

            programme_matches.append(grading_system)

        elif grading_system.programme_id is None:

            university_matches.append(grading_system)

    # Prefer programme-specific configurations

    if programme_matches:

        if len(programme_matches) > 1:
            raise ValueError(
                "Multiple programme-specific grading systems found."
            )

        return programme_matches[0]

    # Fall back to university-wide configuration

    if university_matches:

        if len(university_matches) > 1:
            raise ValueError(
                "Multiple university-wide grading systems found."
            )

        return university_matches[0]

    # Missing configuration is incomplete information

    return None


# Resolve grading systems for academic profiles

def resolve_profile_grading_systems(
    profiles,
    programmes,
    grading_systems
):

    programme_lookup = build_lookup(
        programmes,
        "programme_id"
    )

    resolved = {}

    for profile in profiles:

        if profile.programme_id not in programme_lookup:

            raise ValueError(
                "Profile references a nonexistent programme."
            )

        programme = programme_lookup[
            profile.programme_id
        ]

        grading_system = select_grading_system(
            programme,
            grading_systems
        )

        if grading_system is not None:

            validate_profile_grading_system(
                profile,
                programme,
                grading_system
            )

        resolved[profile.profile_id] = grading_system

    return resolved


# Validate grades using the appropriate configuration

def validate_profile_grades(
    profiles,
    semesters,
    courses,
    resolved_grading_systems
):

    profile_lookup = build_lookup(
        profiles,
        "profile_id"
    )

    semester_lookup = build_lookup(
        semesters,
        "semester_id"
    )

    warnings = []

    for semester in semesters:

        profile = profile_lookup[
            semester.profile_id
        ]

        if semester.reported_gpa is not None:

            validate_grade_points(
                semester.reported_gpa,
                profile.maximum_grade_point
            )

    for course in courses:

        semester = semester_lookup[
            course.semester_id
        ]

        profile = profile_lookup[
            semester.profile_id
        ]

        grading_system = resolved_grading_systems[
            profile.profile_id
        ]

        # Numerical grade points can be range-checked

        if course.grade_points is not None:

            validate_grade_points(
                course.grade_points,
                profile.maximum_grade_point
            )

        # Letter grades require a grading configuration

        if grading_system is None:

            if course.letter_grade is not None:

                warnings.append(
                    f"Letter grade for '{course.course_name}' "
                    "cannot be verified without a grading system."
                )

            continue

        validate_course_grade(
            course,
            grading_system
        )

    return warnings


# Analyse readiness for each academic profile

def analyse_profile_readiness(
    profile,
    semesters,
    courses,
    grading_system,
    assessment_summary
):

    profile_semesters = [
        semester
        for semester in semesters
        if semester.profile_id == profile.profile_id
    ]

    semester_ids = {
        semester.semester_id
        for semester in profile_semesters
    }

    profile_courses = [
        course
        for course in courses
        if course.semester_id in semester_ids
    ]

    course_ids = {
        course.course_id
        for course in profile_courses
    }

    warnings = []

    grading_configured = grading_system is not None

    grading_verified = (
        grading_configured
        and grading_system.is_verified
    )

    if not grading_configured:

        warnings.append(
            "No compatible grading configuration found."
        )

    elif not grading_verified:

        warnings.append(
            "Grading configuration requires verification."
        )

    completed_courses = [
        course
        for course in profile_courses
        if course.status == "completed"
    ]

    eligible_courses = []

    unresolved_courses = []

    for course in completed_courses:

        if course.include_in_gpa is False:
            continue

        if (
            course.include_in_gpa is None
            or course.credits is None
            or course.grade_points is None
        ):

            unresolved_courses.append(
                course.course_id
            )

            continue

        eligible_courses.append(course)

    completed_credits = sum(
        course.credits
        for course in eligible_courses
    )

    if unresolved_courses:

        warnings.append(
            "Some completed courses contain incomplete GPA data."
        )

    if completed_credits == 0:

        warnings.append(
            "No positive completed GPA credits are available."
        )

    cgpa_data_ready = (
        grading_verified
        and completed_credits > 0
        and len(unresolved_courses) == 0
    )

    prediction_ready_courses = [
        summary["course_id"]
        for summary in assessment_summary["course_summaries"]
        if (
            summary["course_id"] in course_ids
            and summary["prediction_ready"]
        )
    ]

    return {
        "profile_id": profile.profile_id,

        "grading_system_id": (
            grading_system.grading_system_id
            if grading_configured
            else None
        ),

        "grading_configured": grading_configured,

        "grading_verified": grading_verified,

        "total_semesters": len(profile_semesters),

        "total_courses": len(profile_courses),

        "completed_courses": len(completed_courses),

        "completed_gpa_credits": completed_credits,

        "unresolved_courses": unresolved_courses,

        "cgpa_data_ready": cgpa_data_ready,

        "marks_prediction_ready_courses": (
            prediction_ready_courses
        ),

        "warnings": warnings
    }


# Main integrated validation function

def validate_complete_academic_data(
    universities,
    programmes,
    students,
    profiles,
    semesters,
    courses,
    grading_systems,
    assessments,
    documents,
    units,
    topics,
    outcomes
):

    # Stage 1: Academic relationships

    academic_summary = validate_academic_structure(
        universities,
        programmes,
        students,
        profiles,
        semesters,
        courses
    )

    # Stage 2: Grading and assessment structure

    assessment_summary = (
        validate_grading_assessment_structure(
            universities,
            programmes,
            grading_systems,
            courses,
            assessments
        )
    )

    # Stage 3: Resolve profile grading systems

    resolved_grading_systems = (
        resolve_profile_grading_systems(
            profiles,
            programmes,
            grading_systems
        )
    )

    grade_warnings = validate_profile_grades(
        profiles,
        semesters,
        courses,
        resolved_grading_systems
    )

    # Stage 4: Syllabus relationships

    syllabus_summary = validate_syllabus_structure(
        profiles,
        semesters,
        courses,
        documents,
        units,
        topics,
        outcomes
    )

    # Stage 5: Topic graph validation

    graph_summary = validate_topic_graph(topics)

    # Stage 6: Profile readiness

    profile_summaries = []

    for profile in profiles:

        summary = analyse_profile_readiness(
            profile,
            semesters,
            courses,
            resolved_grading_systems[
                profile.profile_id
            ],
            assessment_summary
        )

        profile_summaries.append(summary)

    # Collect warnings

    warnings = list(grade_warnings)

    warnings.extend(
        syllabus_summary["warnings"]
    )

    for summary in profile_summaries:

        for warning in summary["warnings"]:

            warnings.append(
                f"Profile {summary['profile_id']}: {warning}"
            )

    for summary in assessment_summary["course_summaries"]:

        for warning in summary["warnings"]:

            warnings.append(
                f"Course {summary['course_id']}: {warning}"
            )

    # Generate unified report

    return {
        "is_valid": True,

        "academic": academic_summary,

        "grading_and_assessments": assessment_summary,

        "syllabus": syllabus_summary,

        "topic_graph": graph_summary,

        "profile_summaries": profile_summaries,

        "total_profiles": len(profiles),

        "cgpa_data_ready_profiles": sum(
            1 for summary in profile_summaries
            if summary["cgpa_data_ready"]
        ),

        "total_warnings": len(warnings),

        "warnings": warnings
    }