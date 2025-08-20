# Login

from register import users

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username]["password"] == password:
        print("Login Successful ✅")
        return username
    else:
        print("Invalid username or password. Please try again")
        return None
