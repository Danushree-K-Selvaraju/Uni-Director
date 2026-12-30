# Uni Director - Grading Configuration Demonstration

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.grading_system import GradingSystem

from core.cgpa_calculator import calculate_gpa


# Create university

university = University(
    name="Sample University",
    country="India"
)


# Create programme

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="Computer Science and Engineering",
    regulation="Sample Regulation 2026",
    total_semesters=8
)


# Create grading configuration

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
        {"letter": "B+", "points": 7},
        {"letter": "B", "points": 6},
        {"letter": "C", "points": 5},
        {"letter": "F", "points": 0}
    ]
)


# Display grading configuration

print("========== GRADING CONFIGURATION ==========")

print("University:", grading_system.university_name)

print("Regulation:", grading_system.regulation)

print(
    "Maximum Grade Point:",
    grading_system.maximum_grade_point
)

print("Verified:", grading_system.is_verified)


print("\n----- Available Grades -----")

for grade in grading_system.grades:

    print(
        grade["letter"],
        "->",
        grade["points"]
    )


# Demonstrate source and verification workflow
# This is a fictional source used only for testing.

grading_system.update_source_reference(
    "Fictional demonstration regulation document"
)

grading_system.mark_verified()

print(
    "\nVerification Flag After Demonstration:",
    grading_system.is_verified
)


# Create student

student = Student("Sample Student")


# Create academic profile

profile = AcademicProfile(
    student_id=student.student_id,
    programme_id=programme.programme_id,
    admission_year=2026,
    current_semester=2,
    maximum_grade_point=grading_system.maximum_grade_point,
    target_cgpa=9.2
)


# Create semester

semester = Semester(
    profile_id=profile.profile_id,
    semester_number=2
)


# Create courses

physics = Course(
    semester_id=semester.semester_id,
    course_name="Engineering Physics",
    credits=4,
    include_in_gpa=True
)

java = Course(
    semester_id=semester.semester_id,
    course_name="Java Programming",
    credits=3,
    include_in_gpa=True
)

algebra = Course(
    semester_id=semester.semester_id,
    course_name="Linear Algebra",
    credits=3,
    include_in_gpa=True
)


# Convert grading model into engine format

engine_configuration = grading_system.to_engine_dict()


# Record grades

physics.record_letter_grade(
    "O",
    engine_configuration
)

java.record_letter_grade(
    "A+",
    engine_configuration
)

algebra.record_letter_grade(
    "A",
    engine_configuration
)


# Display course grades

courses = [physics, java, algebra]

print("\n========== COURSE GRADES ==========")

for course in courses:

    print("\nCourse:", course.course_name)

    print("Letter Grade:", course.letter_grade)

    print("Grade Points:", course.grade_points)

    print("Credits:", course.credits)


# Prepare sample GPA data

gpa_subjects = []

for course in courses:

    gpa_subjects.append({
        "credits": course.credits,
        "grade_points": course.grade_points
    })


# Calculate GPA

result = calculate_gpa(gpa_subjects)


print("\n========== ACADEMIC RESULTS ==========")

print("Student:", student.full_name)

print("Semester:", semester.semester_number)

print("Total Credits:", result["total_credits"])

print("Total Credit Points:", result["total_credit_points"])

print("Calculated GPA:", round(result["gpa"], 2))

print("Target CGPA:", profile.target_cgpa)