import re

def check_password_strength(password):
    # Minimum 8 characters
    length_error = len(password) < 8
    # At least one digit
    digit_error = re.search(r"\d", password) is None
    # At least one uppercase letter
    uppercase_error = re.search(r"[A-Z]", password) is None
    # At least one lowercase letter
    lowercase_error = re.search(r"[a-z]", password) is None
    # At least one special character
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Combine results
    errors = [length_error, digit_error, uppercase_error, lowercase_error, symbol_error]

    if all(not e for e in errors):
        return "✅ Strong Password"
    elif sum(errors) == 1:
        return "⚠️ Medium Password (improve it)"
    else:
        return "❌ Weak Password"

# Run the program
password = input("Enter your password: ")
print(check_password_strength(password))

