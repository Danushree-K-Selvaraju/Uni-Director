from database.client import get_supabase_client


def main():

    try:
        supabase = get_supabase_client()

        response = supabase.auth.get_session()

        print("Supabase client initialized.")

        # Send an actual request to Supabase Auth
        supabase.auth.get_user()

        print("Supabase Auth request completed.")

    except Exception as error:

        print("Result:", error)


if __name__ == "__main__":
    main()