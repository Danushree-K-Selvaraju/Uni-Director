# Uni Director - Student Profile Demonstration

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile


# Create university

university = University(
    name="Amrita Vishwa Vidyapeetham",
    country="India",
    campus="Coimbatore"
)


# Create academic programme

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="Computer Science and Engineering",
    regulation="Sample Regulation",
    total_semesters=8
)


# Create student

student = Student(
    full_name="Sample Student",
    email="student@example.com"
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


# Display complete academic profile

print("========== UNI DIRECTOR ==========")

print("\n----- Student Information -----")

print("Student Name:", student.full_name)

print("Email:", student.email)


print("\n----- University Information -----")

print("University:", university.name)

print("Campus:", university.campus)

print("Country:", university.country)


print("\n----- Academic Information -----")

print("Degree:", programme.degree)

print("Specialization:", programme.specialization)

print("Regulation:", programme.regulation)

print("Admission Year:", profile.admission_year)

print("Current Semester:", profile.current_semester)

print("Total Semesters:", programme.total_semesters)


print("\n----- Academic Goals -----")

print("Maximum Grade Point:", profile.maximum_grade_point)

print("Target Graduation CGPA:", profile.target_cgpa)


# Demonstrate updating academic goals

profile.update_target_cgpa(9.5)

print("\nUpdated Target CGPA:", profile.target_cgpa)


# Demonstrate semester progression

profile.update_current_semester(
    new_semester=3,
    total_semesters=programme.total_semesters
)

print("Updated Semester:", profile.current_semester)


# Verify relationships

print("\n----- Relationship Verification -----")

print(
    "Student relationship:",
    profile.student_id == student.student_id
)

print(
    "Programme relationship:",
    profile.programme_id == programme.programme_id
)

print(
    "University relationship:",
    programme.university_id == university.university_id
)