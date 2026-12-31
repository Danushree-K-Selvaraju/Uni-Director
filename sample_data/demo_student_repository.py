from getpass import getpass

from database.client import get_supabase_client
from database.auth import sign_in, sign_out

from database.repositories.student_repository import (
    create_student,
    get_student,
    update_student
)


def main():

    client = get_supabase_client()

    email = input("Enter email: ").strip()
    password = getpass("Enter password: ")

    try:

        sign_in(client, email, password)

        print("Login successful!")

        student = get_student(client)

        if student is None:

            name = input("Enter full name: ")

            create_student(client, name)

            print("Student profile created!")

        else:

            print("Student profile already exists.")

        student = get_student(client)

        print("\n===== STUDENT PROFILE =====")

        print("Student ID:", student["student_id"])
        print("Full name:", student["full_name"])

        choice = input("\nUpdate name? (y/n): ")

        if choice.lower() == "y":

            new_name = input("Enter new name: ")

            update_student(client, new_name)

            print("Profile updated!")
            print(get_student(client))

    except Exception as error:

        print("Error:", error)

    finally:

        sign_out(client)


if __name__ == "__main__":
    main()