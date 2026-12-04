from datetime import date

def age_checker(date_of_birth):
    dob = date.fromisoformat(date_of_birth)
    today = date.today()

    age = today.year - dob.year

    if age >= 16:
        return "Access granted!"
    if age < 16:
        return f"Access denied! You are currently {age} years old and need to be 16 to be granted access."

