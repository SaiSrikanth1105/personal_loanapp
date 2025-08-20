# Eligibility

from register import users

def check_student_eligibility(dob):
    # Returns True if the user is at least 18
    year = int(dob.split("-")[0])
    age = 2025 - year
    return age >= 18

def check_salaried_eligibility(cibil_score):
    # CIBIL score eligibility
    return cibil_score >= 700

def get_eligible_loans(username):
    """Returns (list_of_loan_types, max_student_loan), empty list if none"""
    user = users.get(username)
    if not user:
        return [], 0
    profession = user['profession'].lower()
    loans = []
    max_amount = 0
    if profession == "student":
        dob = user.get("dob", "")
        if check_student_eligibility(dob):
            loans.append("Student Loan")
            max_amount = 50000
    elif profession == "salaried":
        loans = ["Personal Loan", "Business Loan"]
    return loans, max_amount

def check_profession(username):
    user = users.get(username)
    if not user:
        print("User not found.")
        return

    profession = user["profession"].lower()
    pan = user["pan"]
    dob = user["dob"]

    print(f"Profession: {profession.capitalize()}")
    print(f"PAN: {pan}")
    print(f"DOB: {dob}")

    if profession == "student":
        if check_student_eligibility(dob):
            print("Eligible for Student Loan up to ₹50,000")
        else:
            print("Not eligible for Student Loan (must be at least 18 years old)")
    elif profession == "salaried":
        print("Eligible for:")
        print("1. Personal Loan")
        print("2. Business Loan")
    else:
        print("Unknown profession. No loans available.")
