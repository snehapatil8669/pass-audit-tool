from password_audit import analyze_password

password = input("Enter Password: ")

strength, score, feedback = analyze_password(password)

print("\n===== PASSWORD AUDIT REPORT =====")
print("Strength :", strength)
print("Score    :", score)

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)
else:
    print("\nExcellent Password!")