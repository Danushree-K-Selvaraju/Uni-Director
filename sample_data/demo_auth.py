from getpass import getpass

from database.client import get_supabase_client
from database.auth import sign_up, sign_in, sign_out


def main():

    client = get_supabase_client()

    print("\n===== UNI DIRECTOR AUTH =====")
    print("1. Register")
    print("2. Login")

    choice = input("Enter choice: ").strip()

    if choice not in ("1", "2"):
        print("Invalid choice.")
        return

    email = input("Enter email: ").strip()
    password = getpass("Enter password: ")

    try:

        if choice == "1":

            response = sign_up(client, email, password)

            if response.user:
                print("Registration request successful.")
                print("Check your email for confirmation.")
            else:
                print("Registration could not be confirmed.")

        elif choice == "2":

            response = sign_in(client, email, password)

            if response.user and response.session:
                print("Login successful!")
                print("User ID:", response.user.id)
                print("Email:", response.user.email)

                result = client.table(
                    "universities"
                ).select("university_id").limit(1).execute()

                print("Database connection successful!")
                print("Database result:", result.data)

                sign_out(client)

            else:
                print("Login unsuccessful.")

    except Exception as error:

        print("Error:", error)


if __name__ == "__main__":
    main()