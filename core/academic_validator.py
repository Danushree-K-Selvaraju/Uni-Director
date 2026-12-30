# Uni Director - Academic Relationship Validator

from core.validators import (
    validate_text,
    validate_positive_integer,
    validate_grade_points
)


# Create a lookup dictionary and detect duplicate IDs

def build_lookup(records, id_attribute):

    lookup = {}

    for record in records:

        record_id = validate_text(
            getattr(record, id_attribute),
            id_attribute
        )

        if record_id in lookup:

            raise ValueError(
                f"Duplicate {id_attribute}: {record_id}"
            )

        lookup[record_id] = record

    return lookup


# Validate programme-university relationship

def validate_programme_relationship(
    programme,
    university_lookup
):

    if programme.university_id not in university_lookup:

        raise ValueError(
            f"Programme '{programme.specialization}' "
            "references a nonexistent university."
        )

    return True


# Validate academic profile relationships

def validate_profile_relationship(
    profile,
    student_lookup,
    programme_lookup
):

    # Check student existence

    if profile.student_id not in student_lookup:

        raise ValueError(
            "Academic profile references "
            "a nonexistent student."
        )

    # Check programme existence

    if profile.programme_id not in programme_lookup:

        raise ValueError(
            "Academic profile references "
            "a nonexistent programme."
        )

    programme = programme_lookup[
        profile.programme_id
    ]

    # Validate semester numbers

    validate_positive_integer(
        profile.current_semester,
        "Current semester"
    )

    validate_positive_integer(
        programme.total_semesters,
        "Programme duration"
    )

    # Check current semester against programme duration

    if profile.current_semester > programme.total_semesters:

        raise ValueError(
            "Current semester cannot exceed "
            "programme duration."
        )

    # Validate target CGPA against profile scale

    if profile.target_cgpa is not None:

        validate_grade_points(
            profile.target_cgpa,
            profile.maximum_grade_point
        )

    return True


# Validate semester relationships

def validate_semester_relationship(
    semester,
    profile_lookup,
    programme_lookup
):

    # Check academic profile existence

    if semester.profile_id not in profile_lookup:

        raise ValueError(
            "Semester references a nonexistent "
            "academic profile."
        )

    profile = profile_lookup[
        semester.profile_id
    ]

    # Check programme existence

    if profile.programme_id not in programme_lookup:

        raise ValueError(
            "Semester's academic profile references "
            "a nonexistent programme."
        )

    programme = programme_lookup[
        profile.programme_id
    ]

    # Validate semester number

    validate_positive_integer(
        semester.semester_number,
        "Semester number"
    )

    validate_positive_integer(
        programme.total_semesters,
        "Programme duration"
    )

    # Check semester number against programme duration

    if semester.semester_number > programme.total_semesters:

        raise ValueError(
            f"Semester {semester.semester_number} "
            "exceeds programme duration."
        )

    # Validate reported semester GPA

    if semester.reported_gpa is not None:

        validate_grade_points(
            semester.reported_gpa,
            profile.maximum_grade_point
        )

    return True


# Validate course relationships

def validate_course_relationship(
    course,
    semester_lookup,
    profile_lookup
):

    # Check semester existence

    if course.semester_id not in semester_lookup:

        raise ValueError(
            f"Course '{course.course_name}' "
            "references a nonexistent semester."
        )

    semester = semester_lookup[
        course.semester_id
    ]

    # Check academic profile existence

    if semester.profile_id not in profile_lookup:

        raise ValueError(
            "Course semester references "
            "a nonexistent academic profile."
        )

    profile = profile_lookup[
        semester.profile_id
    ]

    # Validate course grade points

    if course.grade_points is not None:

        validate_grade_points(
            course.grade_points,
            profile.maximum_grade_point
        )

    return True


# Detect duplicate semester numbers

def validate_unique_semesters(semesters):

    seen_semesters = set()

    for semester in semesters:

        semester_key = (
            semester.profile_id,
            semester.semester_number
        )

        if semester_key in seen_semesters:

            raise ValueError(
                f"Duplicate semester number: "
                f"{semester.semester_number} "
                f"for profile {semester.profile_id}."
            )

        seen_semesters.add(semester_key)

    return True


# Detect duplicate course codes within a semester

def validate_unique_course_codes(courses):

    seen_courses = set()

    for course in courses:

        # Missing course codes are allowed

        if not course.course_code.strip():

            continue

        course_key = (
            course.semester_id,
            course.course_code.strip().casefold()
        )

        if course_key in seen_courses:

            raise ValueError(
                f"Duplicate course code "
                f"'{course.course_code}' "
                "within the same semester."
            )

        seen_courses.add(course_key)

    return True


# Validate the complete academic structure

def validate_academic_structure(
    universities,
    programmes,
    students,
    profiles,
    semesters,
    courses
):

    # Build lookup dictionaries

    university_lookup = build_lookup(
        universities,
        "university_id"
    )

    programme_lookup = build_lookup(
        programmes,
        "programme_id"
    )

    student_lookup = build_lookup(
        students,
        "student_id"
    )

    profile_lookup = build_lookup(
        profiles,
        "profile_id"
    )

    semester_lookup = build_lookup(
        semesters,
        "semester_id"
    )

    course_lookup = build_lookup(
        courses,
        "course_id"
    )

    # Validate programmes

    for programme in programmes:

        validate_programme_relationship(
            programme,
            university_lookup
        )

    # Validate academic profiles

    for profile in profiles:

        validate_profile_relationship(
            profile,
            student_lookup,
            programme_lookup
        )

    # Validate semesters

    for semester in semesters:

        validate_semester_relationship(
            semester,
            profile_lookup,
            programme_lookup
        )

    # Check duplicate semesters

    validate_unique_semesters(semesters)

    # Validate courses

    for course in courses:

        validate_course_relationship(
            course,
            semester_lookup,
            profile_lookup
        )

    # Check duplicate course codes

    validate_unique_course_codes(courses)

    # Return validation summary

    return {
        "is_valid": True,
        "total_universities": len(university_lookup),
        "total_programmes": len(programme_lookup),
        "total_students": len(student_lookup),
        "total_profiles": len(profile_lookup),
        "total_semesters": len(semester_lookup),
        "total_courses": len(course_lookup)
    }