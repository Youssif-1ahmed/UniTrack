def login_user(username, password):
    if username == "admin" and password == "123":
        return {"username": "admin"}
    return None

def set_current_user(user):
    pass