def login(username, password):
    if username == "admin" and password == "12345":
        return True
    return False

def logout():
    print("Пользователь вышел из системы")
