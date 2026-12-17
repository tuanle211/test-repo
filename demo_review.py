def get_email(user):
    # A database lookup may return None when the user is missing.
    return user.email
