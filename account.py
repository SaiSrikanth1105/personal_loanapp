# Account details

from register import users

def show_account(username):
    if username in users:
        user = users[username]
        print("\n--- Account Details ---")
        print(f"Username: {username}")
        print(f"Email: {user['email']}")
        print(f"Profession: {user['profession']}")
        print(f"PAN: {user['pan']}")
        print(f"DOB: {user['dob']}")
    else:
        print("Account not found.")
