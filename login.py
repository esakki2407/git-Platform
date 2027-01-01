def login(username, password):
    if username == "admin" and password == "admin123":
        print("Login successful!")
        return True
    else:
        print("Login failed!")
        return False
if __name__ == "__main__":
    login("admin", "admin123") hhghs