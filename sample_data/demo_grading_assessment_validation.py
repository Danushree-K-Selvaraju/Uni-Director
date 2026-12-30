# Uni Director - Grading and Assessment Validation Demo

from models.university import University
from models.programme import Programme
from models.student import Student
from models.academic_profile import AcademicProfile
from models.semester import Semester
from models.course import Course
from models.assessment import Assessment
from models.grading_system import GradingSystem

from core.grading_assessment_validator import (
    validate_profile_grading_system,
    validate_course_grade,
    analyse_assessment_structure,
    prepare_prediction_data,
    validate_grading_assessment_structure
)

from core.marks_predictor import predict_marks


# Create university

university = University(
    "Sample University",
    "India"
)


# Create programme

programme = Programme(
    university_id=university.university_id,
    degree="B.Tech",
    specialization="CSE",
    regulation="2026",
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
        {"letter": "B", "points": 6},
        {"letter": "F", "points": 0}
    ]
)


# Create student and profile

student = Student("Sample Student")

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
    semester_number=2
)


# Create course

course = Course(
    semester_id=semester.semester_id,
    course_name="Engineering Physics",
    course_code="PHY101",
    credits=4
)


# Validate grading compatibility

print("========== UNI DIRECTOR ==========")

print("\n----- Grading Compatibility -----")

result = validate_profile_grading_system(
    profile,
    programme,
    grading_system
)

print("Compatible:", result)


# Demonstrate grade consistency

course.record_letter_grade(
    "A+",
    grading_system.to_engine_dict()
)

print("Letter Grade:", course.letter_grade)

print("Grade Points:", course.grade_points)

print(
    "Grade Valid:",
    validate_course_grade(course, grading_system)
)

# Remove sample grade because course is ongoing

course.clear_grade()


# Create assessments

periodical1 = Assessment(
    course_id=course.course_id,
    name="Periodical 1",
    maximum_marks=50,
    weightage=20,
    obtained_marks=42
)

periodical2 = Assessment(
    course_id=course.course_id,
    name="Periodical 2",
    maximum_marks=50,
    weightage=20,
    obtained_marks=45
)

assignment = Assessment(
    course_id=course.course_id,
    name="Assignment",
    maximum_marks=20,
    weightage=10,
    obtained_marks=18
)

end_semester = Assessment(
    course_id=course.course_id,
    name="End Semester",
    maximum_marks=100,
    weightage=50
)


assessments = [
    periodical1,
    periodical2,
    assignment,
    end_semester
]


# Validate overall grading and assessment structure

overall = validate_grading_assessment_structure(
    [university],
    [programme],
    [grading_system],
    [course],
    assessments
)

print("\n----- Overall Validation -----")

print("Structure Valid:", overall["is_valid"])

print(
    "Prediction Ready Courses:",
    overall["prediction_ready_courses"]
)


# Analyse assessment structure

summary = analyse_assessment_structure(
    course,
    assessments
)

print("\n----- Assessment Structure -----")

for key, value in summary.items():

    print(key, ":", value)


# Prepare prediction data

prediction_data = prepare_prediction_data(
    course,
    assessments
)


# Run existing marks prediction engine

result = predict_marks(
    prediction_data,
    target_percentage=90
)

print("\n----- Marks Prediction -----")

print("Target:", result["target_percentage"])

print(
    "Earned Weighted Marks:",
    result["earned_weighted_marks"]
)

print(
    "Maximum Achievable:",
    result["maximum_achievable_percentage"]
)

print("Status:", result["status"])


for target in result["assessment_targets"]:

    print(
        target["name"],
        "Required Marks:",
        round(target["required_marks"], 2),
        "/",
        target["maximum_marks"]
    )


# Demonstrate missing weightage

print("\n----- Missing Weightage -----")

end_semester.update_weightage(None)

summary = analyse_assessment_structure(
    course,
    assessments
)

print(
    "Prediction Ready:",
    summary["prediction_ready"]
)

print("Warnings:", summary["warnings"])


# Restore weightage

end_semester.update_weightage(50)


# Demonstrate cancelled assessment

print("\n----- Cancelled Assessment -----")

end_semester.update_status("cancelled")

summary = analyse_assessment_structure(
    course,
    assessments
)

print(
    "Prediction Ready:",
    summary["prediction_ready"]
)

print("Warnings:", summary["warnings"])


# Restore assessment status

end_semester.update_status("upcoming")


# Final validation

print("\n----- Final Validation -----")

summary = analyse_assessment_structure(
    course,
    assessments
)

print(
    "Prediction Ready:",
    summary["prediction_ready"]
)