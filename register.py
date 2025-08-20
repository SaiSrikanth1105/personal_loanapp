# Register

users = {
    "saisrikanth": {
        "email": "sai@gmail.com",
        "password": "1234",
        "profession": "salaried",
        "pan": "ABCDE1234F",
        "dob": "1999-05-11"
    }
}

def register():
    email_id = input("Enter Email id: ")
    username = input("Enter username: ")
    if username in users:
        print("Username already exists. Try another one")
        return
    if any(user["email"] == email_id for user in users.values()):
        print("User already exists. Please login")
        return
    password = input("Enter password: ")
    profession = input("Enter your profession (student/salaried): ").lower()
    pan = input("Enter your PAN number (ABCDE1234F): ")
    dob = input("Enter your DOB (YYYY-MM-DD): ")

    # To Save a new user
    users[username] = {
        "email": email_id,
        "password": password,
        "profession": profession,
        "pan": pan,
        "dob": dob
    }
    print("Registration successful")
