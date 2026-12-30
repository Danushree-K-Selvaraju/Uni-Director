# Uni Director - Syllabus Validation Demo

from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.syllabus_document import SyllabusDocument
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic
from models.course_outcome import CourseOutcome

from core.syllabus_validator import (
    validate_syllabus_structure
)


# Create academic profile

profile = AcademicProfile(
    student_id="sample-student-id",
    programme_id="sample-programme-id",
    admission_year=2026,
    current_semester=2,
    maximum_grade_point=10
)


# Create semester

semester = Semester(
    profile_id=profile.profile_id,
    semester_number=2
)


# Create courses

java = Course(
    semester_id=semester.semester_id,
    course_name="Object Oriented Programming",
    course_code="CSE101"
)

physics = Course(
    semester_id=semester.semester_id,
    course_name="Engineering Physics",
    course_code="PHY101"
)


# Create syllabus document

document = SyllabusDocument(
    profile_id=profile.profile_id,
    original_filename="Sample_Syllabus.pdf"
)

document.start_extraction()

document.complete_extraction(
    extracted_text="Sample syllabus content",
    total_pages=50
)


# Create syllabus units

java_unit = SyllabusUnit(
    course_id=java.course_id,
    unit_number=1,
    title="Inheritance",
    source_document_id=document.document_id,
    source_page_start=12,
    source_page_end=14
)

physics_unit = SyllabusUnit(
    course_id=physics.course_id,
    unit_number=1,
    title="Quantum Physics"
)


# Create topics

inheritance = Topic(
    unit_id=java_unit.unit_id,
    title="Types of Inheritance",
    topic_number=1,
    source_document_id=document.document_id,
    source_page_start=12
)

single = Topic(
    unit_id=java_unit.unit_id,
    title="Single Inheritance",
    topic_number=1,
    parent_topic_id=inheritance.topic_id
)

quantum = Topic(
    unit_id=physics_unit.unit_id,
    title="Photoelectric Effect",
    topic_number=1
)


# Create course outcome

outcome = CourseOutcome(
    course_id=java.course_id,
    outcome_code="CO1",
    description="Apply inheritance concepts.",
    outcome_number=1,
    associated_topic_ids=[
        inheritance.topic_id,
        single.topic_id
    ]
)


# Store records

profiles = [profile]
semesters = [semester]
courses = [java, physics]
documents = [document]
units = [java_unit, physics_unit]
topics = [inheritance, single, quantum]
outcomes = [outcome]


# Reusable validation function

def run_validation():

    return validate_syllabus_structure(
        profiles,
        semesters,
        courses,
        documents,
        units,
        topics,
        outcomes
    )


# Validate correct structure

print("========== UNI DIRECTOR ==========")

print("\n----- Valid Syllabus Structure -----")

result = run_validation()

for key, value in result.items():
    print(key, ":", value)


# Test invalid source page

print("\n----- Invalid Source Page -----")

java_unit.update_source(
    document.document_id,
    48,
    55
)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    java_unit.update_source(
        document.document_id,
        12,
        14
    )


# Test incorrect parent topic

print("\n----- Invalid Parent Topic -----")

single.update_parent_topic(
    quantum.topic_id
)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    single.update_parent_topic(
        inheritance.topic_id
    )


# Test incorrect course outcome mapping

print("\n----- Invalid Outcome Mapping -----")

outcome.add_topic(quantum.topic_id)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    outcome.remove_topic(
        quantum.topic_id
    )


# Test duplicate unit

print("\n----- Duplicate Unit -----")

duplicate = SyllabusUnit(
    course_id=java.course_id,
    unit_number=1,
    title="Duplicate Unit"
)

units.append(duplicate)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    units.remove(duplicate)


# Final validation

print("\n----- Final Validation -----")

print(
    "Syllabus Structure Valid:",
    run_validation()["is_valid"]
)