# Uni Director - Main Application

from core.cgpa_calculator import calculate_gpa
from core.cumulative_cgpa import calculate_cgpa
from core.target_cgpa import calculate_required_gpa
from core.marks_predictor import predict_marks

from core.grade_system import (
    create_grade_system,
    get_grade_points,
    get_available_grades
)

# 1. Semester GPA Calculator

def semester_gpa(grade_system=None):

    subjects = []

    use_letter_grades = False

    if grade_system is not None:

        print("\nGrading system:",
              grade_system["university_name"])

        print("1. Enter letter grades")
        print("2. Enter numerical grade points")

        mode = input("Choose input method: ").strip()

        if mode == "1":
            use_letter_grades = True

        elif mode == "2":
            use_letter_grades = False

        else:
            raise ValueError("Invalid input method.")

    number_of_subjects = int(
        input("Enter number of subjects: ")
    )

    if number_of_subjects <= 0:
        raise ValueError("At least one subject is required.")

    for i in range(number_of_subjects):

        print("\nSubject", i + 1)

        name = input("Enter subject name: ").strip()

        if not name:
            raise ValueError("Subject name cannot be empty.")

        credits = float(input("Enter credits: "))

        if use_letter_grades:

            available_grades = get_available_grades(
                grade_system
            )

            print("Available grades:",
                  ", ".join(available_grades))

            letter = input("Enter letter grade: ")

            grade_points = get_grade_points(
                letter,
                grade_system
            )

        else:

            grade_points = float(
                input("Enter grade points: ")
            )

        if grade_system is not None:

            maximum = grade_system["maximum_grade_point"]

            if not 0 <= grade_points <= maximum:

                raise ValueError(
                    "Grade points are outside the grading scale."
                )

        subjects.append({
            "name": name,
            "credits": credits,
            "grade_points": grade_points
        })

    result = calculate_gpa(subjects)

    print("\n========== RESULTS ==========")

    print("Total Credits:",
          result["total_credits"])

    print("Total Credit Points:",
          result["total_credit_points"])

    print("Semester GPA:",
          round(result["gpa"], 2))


# 2. Cumulative CGPA Calculator

def cumulative_cgpa():

    semesters = []

    number_of_semesters = int(
        input("Enter number of completed semesters: ")
    )

    for i in range(number_of_semesters):

        print("\nSemester", i + 1)

        gpa = float(input("Enter semester GPA: "))
        credits = float(input("Enter semester credits: "))

        semesters.append({
            "gpa": gpa,
            "credits": credits
        })

    result = calculate_cgpa(semesters)

    print("\n========== RESULTS ==========")
    print("Completed Semesters:", result["total_semesters"])
    print("Total Credits:", result["total_credits"])
    print("Total Credit Points:", result["total_credit_points"])
    print("Cumulative CGPA:", round(result["cgpa"], 2))


# 3. Target CGPA Predictor

def target_cgpa_predictor(grade_system=None):

    print("\n----- Target CGPA Predictor -----")

    current_cgpa = float(input("Enter current CGPA: "))

    completed_credits = float(
        input("Enter completed credits: ")
    )

    remaining_credits = float(
        input("Enter remaining credits: ")
    )

    target_cgpa = float(
        input("Enter target graduation CGPA: ")
    )

    if grade_system is not None:
        maximum_grade_point = grade_system["maximum_grade_point"]
        print("Maximum Grade Point:", maximum_grade_point)
    else:
        maximum_grade_point = float(
            input("Enter maximum possible grade point: ")
    )

    result = calculate_required_gpa(
        current_cgpa,
        completed_credits,
        remaining_credits,
        target_cgpa,
        maximum_grade_point
    )

    print("\n========== RESULTS ==========")
    print("Current CGPA:", result["current_cgpa"])
    print("Target CGPA:", result["target_cgpa"])
    print("Total Credits:", result["total_credits"])

    print("Required Future GPA:",
          round(result["required_gpa"], 4))

    print("Maximum Achievable CGPA:",
          round(result["maximum_achievable_cgpa"], 4))

    print("Status:", result["status"])


# 4. Marks Predictor

def marks_predictor():

    print("\n----- Marks Predictor -----")

    subject_name = input("Enter subject name: ").strip()

    if not subject_name:
        raise ValueError("Subject name cannot be empty.")

    assessments = []

    number_of_assessments = int(
        input("Enter number of assessments: ")
    )

    if number_of_assessments <= 0:
        raise ValueError("At least one assessment is required.")

    for i in range(number_of_assessments):

        print("\nAssessment", i + 1)

        name = input("Enter assessment name: ").strip()

        maximum_marks = float(
            input("Enter maximum marks: ")
        )

        weightage = float(
            input("Enter weightage (%): ")
        )

        completed = input(
            "Is this assessment completed? (yes/no): "
        ).strip().lower()

        if completed == "yes":

            obtained_marks = float(
                input("Enter obtained marks: ")
            )

        elif completed == "no":

            obtained_marks = None

        else:

            raise ValueError("Please enter yes or no.")

        assessments.append({
            "name": name,
            "maximum_marks": maximum_marks,
            "weightage": weightage,
            "obtained_marks": obtained_marks
        })

    target_percentage = float(
        input("\nEnter target percentage: ")
    )

    result = predict_marks(
        assessments,
        target_percentage
    )

    print("\n========== RESULTS ==========")

    print("Subject:", subject_name)

    print("Target Percentage:",
          result["target_percentage"], "%")

    print("Earned Weighted Marks:",
          round(result["earned_weighted_marks"], 2))

    print("Remaining Weightage:",
          round(result["remaining_weightage"], 2), "%")

    print("Maximum Achievable Percentage:",
          round(result["maximum_achievable_percentage"], 2), "%")

    print("Status:", result["status"])

    if result["required_percentage"] is not None:

        print("Required Percentage:",
              round(result["required_percentage"], 4), "%")

        if result["assessment_targets"]:

            print("\n----- Assessment Targets -----")

            for assessment in result["assessment_targets"]:

                print(
                    assessment["name"], ":",
                    round(assessment["required_marks"], 4),
                    "/",
                    assessment["maximum_marks"]
                )

# 5. Configure Grading System

def configure_grading_system():

    print("\n----- Configure Grading System -----")

    university_name = input(
        "Enter university name: "
    ).strip()

    regulation = input(
        "Enter academic regulation: "
    ).strip()

    maximum_grade_point = float(
        input("Enter maximum grade point: ")
    )

    number_of_grades = int(
        input("Enter number of grade categories: ")
    )

    if number_of_grades <= 0:
        raise ValueError("At least one grade is required.")

    grades = []

    for i in range(number_of_grades):

        print("\nGrade", i + 1)

        letter = input("Enter letter grade: ")

        points = float(
            input("Enter corresponding grade points: ")
        )

        grades.append({
            "letter": letter,
            "points": points
        })

    grade_system = create_grade_system(
        university_name,
        regulation,
        maximum_grade_point,
        grades
    )

    print("\nGrading system configured successfully!")

    return grade_system

# 6. View Grading System

def view_grading_system(grade_system):

    if grade_system is None:

        print("\nNo grading system configured.")
        print("Please configure your grading system first.")

        return

    print("\n========== GRADING SYSTEM ==========")

    print("University:", grade_system["university_name"])

    print("Regulation:", grade_system["regulation"])

    print("Maximum Grade Point:",
          grade_system["maximum_grade_point"])

    print("\nLetter Grade\tGrade Points")

    for letter, points in grade_system["grades"].items():

        print(f"{letter}\t\t{points}")


# 7. Letter Grade Converter

def grade_converter(grade_system):

    if grade_system is None:

        print("\nPlease configure your grading system first.")

        return

    print("\n----- Grade Converter -----")

    available_grades = get_available_grades(
        grade_system
    )

    print("Available grades:", ", ".join(available_grades))

    letter = input("Enter your letter grade: ")

    points = get_grade_points(
        letter,
        grade_system
    )

    print("\nLetter Grade:", letter.strip().upper())

    print("Grade Points:", points)

# Main Application Menu

def main():

    grade_system = None

    while True:

        print("\n========== UNI DIRECTOR ==========")

        print("1. Semester GPA Calculator")
        print("2. Cumulative CGPA Calculator")
        print("3. Target CGPA Predictor")
        print("4. Marks Predictor")
        print("5. Configure Grading System")
        print("6. View Grading System")
        print("7. Letter Grade Converter")
        print("8. Exit")

        if grade_system is not None:

            print("\nActive Grading System:",
                  grade_system["university_name"])

        else:

            print("\nGrading System: Not configured")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":
                semester_gpa(grade_system)

            elif choice == "2":
                cumulative_cgpa()

            elif choice == "3":
                target_cgpa_predictor(grade_system)

            elif choice == "4":
                marks_predictor()

            elif choice == "5":
                grade_system = configure_grading_system()

            elif choice == "6":
                view_grading_system(grade_system)

            elif choice == "7":
                grade_converter(grade_system)

            elif choice == "8":
                print("Thank you for using Uni Director!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":
    main()
