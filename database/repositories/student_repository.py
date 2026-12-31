from supabase import Client


def create_student(client: Client, full_name: str):

    user = client.auth.get_user().user

    if user is None:
        raise ValueError("Authentication required.")

    if not full_name.strip():
        raise ValueError("Full name is required.")

    response = client.table("students").insert({
        "auth_user_id": user.id,
        "full_name": full_name.strip()
    }).execute()

    return response.data


def get_student(client: Client):

    user = client.auth.get_user().user

    if user is None:
        raise ValueError("Authentication required.")

    response = client.table("students").select(
        "*"
    ).eq("auth_user_id", user.id).execute()

    return response.data[0] if response.data else None


def update_student(client: Client, full_name: str):

    user = client.auth.get_user().user

    if user is None:
        raise ValueError("Authentication required.")

    if not full_name.strip():
        raise ValueError("Full name is required.")

    response = client.table("students").update({
        "full_name": full_name.strip()
    }).eq("auth_user_id", user.id).execute()

    return response.data