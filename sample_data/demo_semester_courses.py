# Uni Director - Semester and Course Demonstration

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course

from core.grade_system import create_grade_system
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
    specialization="CSE",
    regulation="Sample Regulation",
    total_semesters=8
)


# Create student

student = Student("Sample Student")


# Create academic profile

profile = AcademicProfile(
    student_id=student.student_id,
    programme_id=programme.programme_id,
    admission_year=2026,
    current_semester=2,
    maximum_grade_point=10,
    target_cgpa=9.2
)


# Create semester

semester = Semester(
    profile_id=profile.profile_id,
    semester_number=2,
    academic_year="2026-2027",
    status="in_progress"
)


# Configure grading system

grade_system = create_grade_system(
    university.name,
    programme.regulation,
    profile.maximum_grade_point,
    [
        {"letter": "O", "points": 10},
        {"letter": "A+", "points": 9},
        {"letter": "A", "points": 8},
        {"letter": "F", "points": 0}
    ]
)


# Create courses

physics = Course(
    semester_id=semester.semester_id,
    course_code="PHY101",
    course_name="Engineering Physics",
    credits=4,
    include_in_gpa=True
)

java = Course(
    semester_id=semester.semester_id,
    course_code="CSE102",
    course_name="Java Programming",
    credits=3,
    include_in_gpa=True
)

algebra = Course(
    semester_id=semester.semester_id,
    course_code="MAT103",
    course_name="Linear Algebra",
    credits=3,
    include_in_gpa=True
)


# Record course grades

physics.record_letter_grade("O", grade_system)

java.record_letter_grade("A+", grade_system)

algebra.record_letter_grade("A", grade_system)


# Update course statuses

physics.update_status("completed")

java.update_status("completed")

algebra.update_status("completed")


# Store courses in a list

courses = [physics, java, algebra]


# Display course details

print("========== SEMESTER COURSES ==========")

for course in courses:

    print("\nCourse:", course.course_name)

    print("Code:", course.course_code)

    print("Credits:", course.credits)

    print("Letter Grade:", course.letter_grade)

    print("Grade Points:", course.grade_points)


# Prepare data for GPA calculation

gpa_subjects = []

for course in courses:

    if course.include_in_gpa is None:

        raise ValueError(
            f"GPA inclusion is unknown for {course.course_name}."
        )

    if course.include_in_gpa is False:

        continue

    if course.credits is None:

        raise ValueError(
            f"Credits are unknown for {course.course_name}."
        )

    if course.grade_points is None:

        raise ValueError(
            f"Grade is unavailable for {course.course_name}."
        )

    gpa_subjects.append({
        "name": course.course_name,
        "credits": course.credits,
        "grade_points": course.grade_points
    })


# Calculate semester GPA

result = calculate_gpa(gpa_subjects)


# Display results

print("\n========== SEMESTER RESULTS ==========")

print("Semester:", semester.semester_number)

print("Total GPA Credits:", result["total_credits"])

print("Total Credit Points:", result["total_credit_points"])

print("Calculated GPA:", round(result["gpa"], 2))