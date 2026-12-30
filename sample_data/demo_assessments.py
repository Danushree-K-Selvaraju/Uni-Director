# Uni Director - Assessment Demonstration
print("Assessment demonstration started")
from datetime import date

from models.course import Course
from models.assessment import Assessment

from core.marks_predictor import predict_marks


# Create a sample course

course = Course(
    semester_id="sample-semester-id",
    course_name="Engineering Physics",
    course_code="PHY101",
    credits=4,
    status="in_progress"
)


# Create assessment objects

periodical1 = Assessment(
    course_id=course.course_id,
    name="Periodical 1",
    maximum_marks=50,
    weightage=20,
    assessment_type="Internal Examination",
    obtained_marks=42
)


periodical2 = Assessment(
    course_id=course.course_id,
    name="Periodical 2",
    maximum_marks=50,
    weightage=20,
    assessment_type="Internal Examination",
    obtained_marks=45
)


assignment = Assessment(
    course_id=course.course_id,
    name="Assignment",
    maximum_marks=20,
    weightage=10,
    assessment_type="Assignment",
    obtained_marks=18
)


end_semester = Assessment(
    course_id=course.course_id,
    name="End Semester",
    maximum_marks=100,
    weightage=50,
    assessment_type="Final Examination",
    scheduled_date=date(2027, 4, 20)
)


# Store assessment objects

assessments = [
    periodical1,
    periodical2,
    assignment,
    end_semester
]


# Display assessment details

print("========== UNI DIRECTOR ==========")

print("Course:", course.course_name)

print("\n========== ASSESSMENTS ==========")


for assessment in assessments:

    print("\nAssessment:", assessment.name)

    print("Maximum Marks:", assessment.maximum_marks)

    print("Weightage:", assessment.weightage, "%")

    print("Status:", assessment.status)

    if assessment.obtained_marks is not None:

        print("Obtained Marks:", assessment.obtained_marks)

        print(
            "Percentage:",
            round(assessment.calculate_percentage(), 2)
        )

        print(
            "Weighted Marks:",
            round(assessment.calculate_weighted_marks(), 2)
        )

    else:

        print("Obtained Marks: Not available")


# Convert assessment objects into dictionaries

prediction_data = []

for assessment in assessments:

    prediction_data.append(
        assessment.to_prediction_dict()
    )


# Set a demonstration target percentage

target_percentage = 90


# Predict required marks

result = predict_marks(
    prediction_data,
    target_percentage
)


# Display prediction results

print("\n========== MARKS PREDICTION ==========")

print("Target Percentage:", target_percentage)

print(
    "Earned Weighted Marks:",
    round(result["earned_weighted_marks"], 2)
)

print(
    "Remaining Weightage:",
    result["remaining_weightage"]
)

print(
    "Maximum Achievable Percentage:",
    round(result["maximum_achievable_percentage"], 2)
)

print("Status:", result["status"])


if result["required_percentage"] is not None:

    print(
        "Required Percentage:",
        round(result["required_percentage"], 2)
    )


print("\n========== REMAINING TARGETS ==========")


for target in result["assessment_targets"]:

    print("Assessment:", target["name"])

    print(
        "Required Marks:",
        round(target["required_marks"], 2),
        "/",
        target["maximum_marks"]
    )