
import string
import getpass


def analyze_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    # Determine password strength
    if score == 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MODERATE"
    else:
        strength = "WEAK"

    return score, strength, suggestions


# Main program
print("=" * 40)
print("     PASSWORD STRENGTH ANALYZER")
print("=" * 40)

print("\nEnter a test password.")
print("Do not enter your real account password.")

password = getpass.getpass("Password: ")

score, strength, suggestions = analyze_password(password)

print("\n----- ANALYSIS RESULT -----")

print("Strength:", strength)
print("Security Score:", score, "/ 5")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! All security checks passed.")

print("\nThank you for using Password Analyzer!")
