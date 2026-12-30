# Uni Director - Syllabus Relationship Validator

from core.academic_validator import build_lookup
from core.validators import (
    validate_text,
    validate_positive_integer
)

from models.syllabus_unit import SyllabusUnit


# Identify the academic profile associated with a course

def get_course_profile_id(
    course_id,
    course_lookup,
    semester_lookup,
    profile_lookup
):

    if course_id not in course_lookup:
        raise ValueError(
            "Referenced course does not exist."
        )

    course = course_lookup[course_id]

    if course.semester_id not in semester_lookup:
        raise ValueError(
            "Course references a nonexistent semester."
        )

    semester = semester_lookup[course.semester_id]

    if semester.profile_id not in profile_lookup:
        raise ValueError(
            "Semester references a nonexistent academic profile."
        )

    return semester.profile_id


# Validate syllabus document ownership

def validate_document_relationship(
    document,
    profile_lookup
):

    if document.profile_id not in profile_lookup:
        raise ValueError(
            "Syllabus document references "
            "a nonexistent academic profile."
        )

    if document.total_pages is not None:
        validate_positive_integer(
            document.total_pages,
            "Document page count"
        )

    return True


# Validate source document references

def validate_source_reference(
    record,
    expected_profile_id,
    document_lookup
):

    document_id, page_start, page_end = (
        SyllabusUnit.validate_source(
            record.source_document_id,
            record.source_page_start,
            record.source_page_end
        )
    )

    # Manually entered syllabus content is allowed

    if document_id is None:
        return True

    if document_id not in document_lookup:
        raise ValueError(
            "Referenced source document does not exist."
        )

    document = document_lookup[document_id]

    # Ensure document belongs to the correct profile

    if document.profile_id != expected_profile_id:
        raise ValueError(
            "Source document belongs to a different "
            "academic profile."
        )

    # Validate page boundaries when page count is known

    if page_end is not None:

        if document.total_pages is not None:

            if page_end > document.total_pages:
                raise ValueError(
                    "Source page range exceeds "
                    "document page count."
                )

    return True


# Validate syllabus unit relationships

def validate_unit_relationship(
    unit,
    course_lookup,
    semester_lookup,
    profile_lookup,
    document_lookup
):

    profile_id = get_course_profile_id(
        unit.course_id,
        course_lookup,
        semester_lookup,
        profile_lookup
    )

    validate_source_reference(
        unit,
        profile_id,
        document_lookup
    )

    return True


# Validate topic relationships

def validate_topic_relationship(
    topic,
    unit_lookup,
    topic_lookup,
    course_lookup,
    semester_lookup,
    profile_lookup,
    document_lookup
):

    if topic.unit_id not in unit_lookup:
        raise ValueError(
            "Topic references a nonexistent syllabus unit."
        )

    unit = unit_lookup[topic.unit_id]

    profile_id = get_course_profile_id(
        unit.course_id,
        course_lookup,
        semester_lookup,
        profile_lookup
    )

    # Validate parent topic

    if topic.parent_topic_id is not None:

        if topic.parent_topic_id == topic.topic_id:
            raise ValueError(
                "A topic cannot be its own parent."
            )

        if topic.parent_topic_id not in topic_lookup:
            raise ValueError(
                "Parent topic does not exist."
            )

        parent = topic_lookup[topic.parent_topic_id]

        if parent.unit_id != topic.unit_id:
            raise ValueError(
                "Parent topic and subtopic must "
                "belong to the same unit."
            )

    # Validate prerequisite references

    for prerequisite_id in topic.prerequisite_topic_ids:

        if prerequisite_id == topic.topic_id:
            raise ValueError(
                "A topic cannot be its own prerequisite."
            )

        if prerequisite_id not in topic_lookup:
            raise ValueError(
                "Prerequisite topic does not exist."
            )

        prerequisite = topic_lookup[prerequisite_id]

        if prerequisite.unit_id not in unit_lookup:
            raise ValueError(
                "Prerequisite topic references "
                "a nonexistent unit."
            )

        prerequisite_unit = unit_lookup[
            prerequisite.unit_id
        ]

        prerequisite_profile_id = get_course_profile_id(
            prerequisite_unit.course_id,
            course_lookup,
            semester_lookup,
            profile_lookup
        )

        if prerequisite_profile_id != profile_id:
            raise ValueError(
                "Prerequisite topic belongs to "
                "a different academic profile."
            )

    # Validate source document

    validate_source_reference(
        topic,
        profile_id,
        document_lookup
    )

    return True


# Validate course outcome relationships

def validate_outcome_relationship(
    outcome,
    topic_lookup,
    unit_lookup,
    course_lookup,
    semester_lookup,
    profile_lookup,
    document_lookup
):

    profile_id = get_course_profile_id(
        outcome.course_id,
        course_lookup,
        semester_lookup,
        profile_lookup
    )

    # Validate associated topics

    for topic_id in outcome.associated_topic_ids:

        if topic_id not in topic_lookup:
            raise ValueError(
                "Course outcome references "
                "a nonexistent topic."
            )

        topic = topic_lookup[topic_id]

        if topic.unit_id not in unit_lookup:
            raise ValueError(
                "Associated topic references "
                "a nonexistent syllabus unit."
            )

        unit = unit_lookup[topic.unit_id]

        if unit.course_id != outcome.course_id:
            raise ValueError(
                "Course outcome and associated topic "
                "belong to different courses."
            )

    validate_source_reference(
        outcome,
        profile_id,
        document_lookup
    )

    return True


# Detect duplicate unit numbers

def validate_unique_units(units):

    seen = set()

    for unit in units:

        validate_positive_integer(
            unit.unit_number,
            "Unit number"
        )

        key = (
            unit.course_id,
            unit.unit_number
        )

        if key in seen:
            raise ValueError(
                f"Duplicate unit number: {unit.unit_number}"
            )

        seen.add(key)

    return True


# Detect duplicate topic positions

def validate_unique_topics(topics):

    seen = set()

    for topic in topics:

        validate_positive_integer(
            topic.topic_number,
            "Topic number"
        )

        key = (
            topic.unit_id,
            topic.parent_topic_id,
            topic.topic_number
        )

        if key in seen:
            raise ValueError(
                "Duplicate topic position "
                "within the same hierarchy level."
            )

        seen.add(key)

    return True


# Detect duplicate course outcomes

def validate_unique_outcomes(outcomes):

    seen_codes = set()
    seen_numbers = set()

    for outcome in outcomes:

        code = validate_text(
            outcome.outcome_code,
            "Outcome code"
        ).casefold()

        validate_positive_integer(
            outcome.outcome_number,
            "Outcome number"
        )

        code_key = (
            outcome.course_id,
            code
        )

        number_key = (
            outcome.course_id,
            outcome.outcome_number
        )

        if code_key in seen_codes:
            raise ValueError(
                f"Duplicate outcome code: "
                f"{outcome.outcome_code}"
            )

        if number_key in seen_numbers:
            raise ValueError(
                f"Duplicate outcome number: "
                f"{outcome.outcome_number}"
            )

        seen_codes.add(code_key)
        seen_numbers.add(number_key)

    return True


# Validate complete syllabus structure

def validate_syllabus_structure(
    profiles,
    semesters,
    courses,
    documents,
    units,
    topics,
    outcomes
):

    # Create lookup dictionaries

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

    document_lookup = build_lookup(
        documents,
        "document_id"
    )

    unit_lookup = build_lookup(
        units,
        "unit_id"
    )

    topic_lookup = build_lookup(
        topics,
        "topic_id"
    )

    outcome_lookup = build_lookup(
        outcomes,
        "outcome_id"
    )

    # Validate documents

    for document in document_lookup.values():

        validate_document_relationship(
            document,
            profile_lookup
        )

    # Validate syllabus units

    for unit in unit_lookup.values():

        validate_unit_relationship(
            unit,
            course_lookup,
            semester_lookup,
            profile_lookup,
            document_lookup
        )

    validate_unique_units(unit_lookup.values())

    # Validate topics

    for topic in topic_lookup.values():

        validate_topic_relationship(
            topic,
            unit_lookup,
            topic_lookup,
            course_lookup,
            semester_lookup,
            profile_lookup,
            document_lookup
        )

    validate_unique_topics(topic_lookup.values())

    # Validate course outcomes

    for outcome in outcome_lookup.values():

        validate_outcome_relationship(
            outcome,
            topic_lookup,
            unit_lookup,
            course_lookup,
            semester_lookup,
            profile_lookup,
            document_lookup
        )

    validate_unique_outcomes(
        outcome_lookup.values()
    )

    # Identify unresolved source page boundaries

    unresolved_page_ranges = 0

    syllabus_records = (
        list(unit_lookup.values())
        + list(topic_lookup.values())
        + list(outcome_lookup.values())
    )

    for record in syllabus_records:

        if record.source_document_id is not None:

            document = document_lookup[
                record.source_document_id
            ]

            if (
                record.source_page_start is not None
                and document.total_pages is None
            ):

                unresolved_page_ranges += 1

    warnings = []

    if unresolved_page_ranges > 0:

        warnings.append(
            "Some source page ranges cannot be verified "
            "because document page counts are unknown."
        )

    # Return validation summary

    return {
        "is_valid": True,
        "total_documents": len(document_lookup),
        "total_units": len(unit_lookup),
        "total_topics": len(topic_lookup),
        "total_outcomes": len(outcome_lookup),
        "verified_documents": sum(
            1 for document in document_lookup.values()
            if document.is_ready_for_use()
        ),
        "verified_units": sum(
            1 for unit in unit_lookup.values()
            if unit.is_verified
        ),
        "verified_topics": sum(
            1 for topic in topic_lookup.values()
            if topic.is_verified
        ),
        "verified_outcomes": sum(
            1 for outcome in outcome_lookup.values()
            if outcome.is_verified
        ),
        "unresolved_page_ranges": unresolved_page_ranges,
        "warnings": warnings
    }