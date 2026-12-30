# Uni Director - Academic Validation Demonstration

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course

from core.academic_validator import (
    validate_academic_structure
)


# Create university

university = University(
    name="Sample University",
    country="India",
    campus="Sample Campus"
)


# Create programme

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="Computer Science and Engineering",
    regulation="Sample Regulation 2026",
    total_semesters=8
)


# Create student

student = Student(
    full_name="Sample Student"
)


# Create academic profile

profile = AcademicProfile(
    student_id=student.student_id,
    programme_id=programme.programme_id,
    admission_year=2026,
    current_semester=2,
    maximum_grade_point=10,
    target_cgpa=9.2
)


# Create semesters

semester1 = Semester(
    profile_id=profile.profile_id,
    semester_number=1,
    status="completed",
    reported_gpa=9.1
)

semester2 = Semester(
    profile_id=profile.profile_id,
    semester_number=2,
    status="in_progress"
)


# Create courses

python_course = Course(
    semester_id=semester1.semester_id,
    course_name="Python Programming",
    course_code="CSE101",
    credits=4,
    grade_points=9
)

java_course = Course(
    semester_id=semester2.semester_id,
    course_name="Object Oriented Programming",
    course_code="CSE102",
    credits=4
)

physics_course = Course(
    semester_id=semester2.semester_id,
    course_name="Engineering Physics",
    course_code="PHY101",
    credits=4
)


# Store academic records

universities = [university]

programmes = [programme]

students = [student]

profiles = [profile]

semesters = [semester1, semester2]

courses = [
    python_course,
    java_course,
    physics_course
]


# Helper function for validation

def run_validation():

    return validate_academic_structure(
        universities,
        programmes,
        students,
        profiles,
        semesters,
        courses
    )


# Validate correct academic structure

print("========== UNI DIRECTOR ==========")

print("\n----- Valid Academic Structure -----")

result = run_validation()

for key, value in result.items():

    print(key, ":", value)


# Test invalid university relationship

print("\n----- Invalid University Relationship -----")

original_university_id = programme.university_id

programme.university_id = "invalid-university-id"

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    programme.university_id = original_university_id


# Test invalid semester number

print("\n----- Invalid Semester Number -----")

invalid_semester = Semester(
    profile_id=profile.profile_id,
    semester_number=10
)

semesters.append(invalid_semester)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    semesters.remove(invalid_semester)


# Test duplicate semester

print("\n----- Duplicate Semester -----")

duplicate_semester = Semester(
    profile_id=profile.profile_id,
    semester_number=2
)

semesters.append(duplicate_semester)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    semesters.remove(duplicate_semester)


# Test duplicate course code

print("\n----- Duplicate Course Code -----")

duplicate_course = Course(
    semester_id=semester2.semester_id,
    course_name="Another Java Course",
    course_code="CSE102",
    credits=3
)

courses.append(duplicate_course)

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    courses.remove(duplicate_course)


# Test invalid grade points

print("\n----- Invalid Grade Points -----")

original_grade_points = python_course.grade_points

python_course.grade_points = 12

try:

    run_validation()

except ValueError as error:

    print("Validation Error:", error)

finally:

    python_course.grade_points = original_grade_points


# Final validation

print("\n----- Final Validation -----")

result = run_validation()

print("Academic Structure Valid:", result["is_valid"])