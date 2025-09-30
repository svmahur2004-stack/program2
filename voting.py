# voting_eligibility.py

def check_voting_eligibility(age):
    if age >= 18:
        return "You are eligible to vote."
    else:
        return "You are not eligible to vote yet."

if __name__ == "__main__":
    try:
        age = int(input("Enter your age: "))
        print(check_voting_eligibility(age))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
