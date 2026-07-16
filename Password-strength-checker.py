import re

password = input("Enter your password: ")

score = 0
feedback = []

# Check password length
if len(password) >= 8:
    score += 1
else:
    feedback.append("Use at least 8 characters.")

# Check uppercase letters
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter.")

# Check lowercase letters
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter.")

# Check numbers
if re.search(r"\d", password):
    score += 1
else:
    feedback.append("Add at least one number.")

# Check special characters
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
else:
    feedback.append("Add at least one special character.")

# Display result
print("\n----- Password Strength Report -----")

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)
else:
    print("\nExcellent! Your password is very secure."import re

password = input("Enter your password: ")

score = 0
feedback = []

# Check password length
if len(password) >= 8:
    score += 1
else:
    feedback.append("Use at least 8 characters.")

# Check uppercase letters
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter.")

# Check lowercase letters
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter.")

# Check numbers
if re.search(r"\d", password):
    score += 1
else:
    feedback.append("Add at least one number.")

# Check special characters
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
else:
    feedback.append("Add at least one special character.")

# Display result
print("\n----- Password Strength Report -----")

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)
else:
    print("\nExcellent! Your password is very secure.")
