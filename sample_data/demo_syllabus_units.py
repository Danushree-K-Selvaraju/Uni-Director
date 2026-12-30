# Uni Director - Syllabus Unit Demonstration

from models.course import Course
from models.syllabus_document import SyllabusDocument
from models.syllabus_unit import SyllabusUnit


# Create a sample syllabus document

document = SyllabusDocument(
    profile_id="sample-profile-id",
    original_filename="CSE_Syllabus.pdf",
    document_type="Detailed Syllabus"
)


# Simulate document extraction

document.start_extraction()

document.complete_extraction(
    extracted_text="""
    Object Oriented Programming

    Unit I: Introduction to OOP
    Unit II: Classes and Objects
    Unit III: Inheritance
    Unit IV: Polymorphism
    Unit V: Exception Handling
    """,
    total_pages=50
)


# Create sample course

course = Course(
    semester_id="sample-semester-id",
    course_name="Object Oriented Programming",
    course_code="CSE101",
    credits=4,
    status="in_progress"
)


# Create syllabus units

unit1 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=1,
    title="Introduction to OOP",
    unit_label="Unit I",
    description="Principles and characteristics of OOP.",
    teaching_hours=8,
    source_document_id=document.document_id,
    source_page_start=12
)


unit2 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=2,
    title="Classes and Objects",
    unit_label="Unit II",
    description="Classes, objects, constructors and methods.",
    teaching_hours=10,
    source_document_id=document.document_id,
    source_page_start=12,
    source_page_end=13
)


unit3 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=3,
    title="Inheritance",
    unit_label="Unit III",
    description="Types of inheritance and code reusability.",
    teaching_hours=8,
    source_document_id=document.document_id,
    source_page_start=13
)


unit4 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=4,
    title="Polymorphism",
    unit_label="Unit IV",
    description="Method overloading and method overriding.",
    teaching_hours=10,
    source_document_id=document.document_id,
    source_page_start=14
)


unit5 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=5,
    title="Exception Handling",
    unit_label="Unit V",
    description="Exceptions and exception handling mechanisms.",
    teaching_hours=9,
    source_document_id=document.document_id,
    source_page_start=14,
    source_page_end=15
)


# Store units in a list

units = [
    unit1,
    unit2,
    unit3,
    unit4,
    unit5
]


# Display course details

print("========== UNI DIRECTOR ==========")

print("Course:", course.course_name)

print("Course Code:", course.course_code)

print("Credits:", course.credits)

print("Source Document:", document.original_filename)


# Display syllabus structure

print("\n========== COURSE SYLLABUS ==========")


for unit in sorted(
    units,
    key=lambda unit: unit.unit_number
):

    print(
        "\n",
        unit.get_display_label(),
        "-",
        unit.title
    )

    print("Description:", unit.description)

    print("Teaching Hours:", unit.teaching_hours)

    print(
        "Source Pages:",
        unit.source_page_start,
        "-",
        unit.source_page_end
    )

    print("Verified:", unit.is_verified)


# Calculate total teaching hours

total_teaching_hours = 0

unknown_hours_count = 0


for unit in units:

    if unit.teaching_hours is None:

        unknown_hours_count += 1

    else:

        total_teaching_hours += unit.teaching_hours


# Display syllabus summary

print("\n========== SYLLABUS SUMMARY ==========")

print("Total Units:", len(units))

print(
    "Known Teaching Hours:",
    total_teaching_hours
)

print(
    "Units With Unknown Hours:",
    unknown_hours_count
)


# Simulate manual review

for unit in units:

    unit.mark_verified()


verified_units = sum(
    1 for unit in units
    if unit.is_verified
)


print("\n========== VERIFICATION ==========")

print("Verified Units:", verified_units)

print("Total Units:", len(units))


# Calculate verification percentage

verification_percentage = (
    verified_units / len(units)
) * 100


print(
    "Verification Progress:",
    round(verification_percentage, 2),
    "%"
)


# Demonstrate correction

unit1.update_title(
    "Introduction to Object Oriented Programming"
)


print("\n========== CORRECTION ==========")

print("Updated Title:", unit1.title)

print("Verified:", unit1.is_verified)