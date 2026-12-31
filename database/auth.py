from supabase import Client


def sign_up(client: Client, email, password):

    return client.auth.sign_up({
        "email": email,
        "password": password
    })


def sign_in(client: Client, email, password):

    return client.auth.sign_in_with_password({
        "email": email,
        "password": password
    })


def sign_out(client: Client):

    return client.auth.sign_out()


def get_current_user(client: Client):

    return client.auth.get_user()