# Uni Director - Integrated Validation Demo

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.assessment import Assessment
from models.grading_system import GradingSystem
from models.syllabus_document import SyllabusDocument
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic
from models.course_outcome import CourseOutcome

from core.integrated_validator import (
    validate_complete_academic_data
)


# University

university = University(
    "Sample University",
    "India"
)


# Programme

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="Computer Science",
    regulation="2026",
    total_semesters=8
)


# Student

student = Student("Sample Student")


# Academic profile

profile = AcademicProfile(
    student_id=student.student_id,
    programme_id=programme.programme_id,
    admission_year=2026,
    current_semester=2,
    maximum_grade_point=10,
    target_cgpa=9.2
)


# Grading configuration

grading_system = GradingSystem(
    university_id=university.university_id,
    university_name=university.name,
    programme_id=programme.programme_id,
    regulation=programme.regulation,
    maximum_grade_point=10,
    grades=[
        {"letter": "O", "points": 10},
        {"letter": "A+", "points": 9},
        {"letter": "A", "points": 8},
        {"letter": "F", "points": 0}
    ],
    source_reference="Illustrative sample regulation"
)

grading_system.mark_verified()


# Semesters

semester1 = Semester(
    profile_id=profile.profile_id,
    semester_number=1,
    status="completed"
)

semester2 = Semester(
    profile_id=profile.profile_id,
    semester_number=2,
    status="in_progress"
)


# Completed course

python_course = Course(
    semester_id=semester1.semester_id,
    course_name="Python Programming",
    course_code="CSE101",
    credits=4,
    status="completed",
    include_in_gpa=True
)

python_course.record_letter_grade(
    "A+",
    grading_system.to_engine_dict()
)


# Ongoing course

java_course = Course(
    semester_id=semester2.semester_id,
    course_name="Java Programming",
    course_code="CSE102",
    credits=4,
    status="in_progress",
    include_in_gpa=True
)


# Assessments

internal = Assessment(
    course_id=java_course.course_id,
    name="Internal Examination",
    maximum_marks=50,
    weightage=40,
    obtained_marks=42
)

final_exam = Assessment(
    course_id=java_course.course_id,
    name="End Semester",
    maximum_marks=100,
    weightage=60
)


# Syllabus document

document = SyllabusDocument(
    profile_id=profile.profile_id,
    original_filename="Sample_Syllabus.pdf"
)

document.start_extraction()

document.complete_extraction(
    "Illustrative Java syllabus content",
    30
)

document.mark_verified()


# Syllabus unit

unit = SyllabusUnit(
    course_id=java_course.course_id,
    unit_number=1,
    title="Object Oriented Programming",
    source_document_id=document.document_id,
    source_page_start=10
)


# Learning topics

classes = Topic(
    unit_id=unit.unit_id,
    title="Classes and Objects",
    topic_number=1
)

inheritance = Topic(
    unit_id=unit.unit_id,
    title="Inheritance",
    topic_number=2,
    prerequisite_topic_ids=[
        classes.topic_id
    ]
)

polymorphism = Topic(
    unit_id=unit.unit_id,
    title="Polymorphism",
    topic_number=3,
    prerequisite_topic_ids=[
        inheritance.topic_id
    ]
)


# Course outcome

outcome = CourseOutcome(
    course_id=java_course.course_id,
    outcome_code="CO1",
    description="Apply object-oriented programming concepts.",
    outcome_number=1,
    associated_topic_ids=[
        classes.topic_id,
        inheritance.topic_id,
        polymorphism.topic_id
    ]
)


# Store academic dataset

dataset = {
    "universities": [university],
    "programmes": [programme],
    "students": [student],
    "profiles": [profile],
    "semesters": [semester1, semester2],
    "courses": [python_course, java_course],
    "grading_systems": [grading_system],
    "assessments": [internal, final_exam],
    "documents": [document],
    "units": [unit],
    "topics": [classes, inheritance, polymorphism],
    "outcomes": [outcome]
}


# Execute integrated validation

result = validate_complete_academic_data(
    **dataset
)


# Display report

print("========== UNI DIRECTOR ==========")

print("\n----- Integrated Validation -----")

print("Dataset Valid:", result["is_valid"])

print("Total Profiles:", result["total_profiles"])

print(
    "CGPA Data Ready Profiles:",
    result["cgpa_data_ready_profiles"]
)

print("\n----- Profile Readiness -----")

for summary in result["profile_summaries"]:

    for key, value in summary.items():

        print(key, ":", value)


print("\n----- Syllabus Summary -----")

print(
    "Documents:",
    result["syllabus"]["total_documents"]
)

print(
    "Units:",
    result["syllabus"]["total_units"]
)

print(
    "Topics:",
    result["syllabus"]["total_topics"]
)

print(
    "Course Outcomes:",
    result["syllabus"]["total_outcomes"]
)


print("\n----- Learning Order -----")

for number, title in enumerate(
    result["topic_graph"]["learning_order_titles"],
    start=1
):

    print(number, "-", title)


print("\n----- Warnings -----")

if result["warnings"]:

    for warning in result["warnings"]:

        print("-", warning)

else:

    print("No warnings.")


# Demonstrate incomplete grading information

print("\n----- Unverified Grading Test -----")

grading_system.mark_unverified()

result = validate_complete_academic_data(
    **dataset
)

print("Dataset Valid:", result["is_valid"])

print(
    "CGPA Data Ready Profiles:",
    result["cgpa_data_ready_profiles"]
)


# Restore sample configuration

grading_system.mark_verified()


# Demonstrate circular dependency

print("\n----- Circular Dependency Test -----")

classes.add_prerequisite(
    polymorphism.topic_id
)

try:

    validate_complete_academic_data(
        **dataset
    )

except ValueError as error:

    print("Validation Error:", error)

finally:

    classes.remove_prerequisite(
        polymorphism.topic_id
    )


print("\n----- Final Validation -----")

result = validate_complete_academic_data(
    **dataset
)

print("Dataset Valid:", result["is_valid"])