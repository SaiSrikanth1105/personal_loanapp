from register import register, users
from login import login
from eligibility import check_profession
from account import show_account
from disbursement import disburse_loan
from loan import calculate_emi
from exit import exit_program

def main():
    while True:
        print("\n--- Loan App Menu ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        
        if choice == "1":
            register()
            
        elif choice == "2":
            username = login()
            if username:
                print(f"Welcome to the Loan App, {username}! 🎉")
                # Show eligible loan types
                profession, eligible_loans = get_eligible_loans(username)
                print(f"Profession: {profession.capitalize()}")
                print("Eligible for:")
                for idx, loan_type in enumerate(eligible_loans, 1):
                    print(f"{idx}. {loan_type}")

                show_account(username)

                # Loan selection flow
                loan_choice = input("Enter the loan type you want to apply for: ").strip().lower()
                if loan_choice not in [l.lower() for l in eligible_loans]:
                    print("You are not eligible for this loan type.")
                    continue

                try:
                    amount = float(input("Enter the amount you want to apply for: ₹"))
                except ValueError:
                    print("Invalid amount entered.")
                    continue

                # For personal and business loans, let user choose rate and tenure
                if loan_choice in ['personal loan', 'business loan']:
                    try:
                        annual_rate = float(input("Enter annual interest rate (%): "))
                        years = int(input("Enter loan tenure (years): "))
                        emi = calculate_emi(amount, annual_rate, years)
                        print(f"Your monthly EMI will be: ₹{emi}")
                    except ValueError:
                        print("Invalid input for rate or tenure.")
                        continue

                # Disburse loan
                disburse_loan(username, amount)

            # Return to main menu
        elif choice == "3":
            exit_program()
        else:
            print("Invalid option. Please try again")


def get_eligible_loans(username):
    user = users.get(username)
    if not user:
        return None, []
    profession = user['profession'].lower()
    if profession == "student":
        # age and eligible amount can be checked from eligibility.py
        # Here just present basic option; eligibility.py prints limits
        return profession, ["Student Loan"]
    elif profession == "salaried":
        return profession, ["Personal Loan", "Business Loan"]
    else:
        return profession, []

if __name__ == "__main__":
    main()
