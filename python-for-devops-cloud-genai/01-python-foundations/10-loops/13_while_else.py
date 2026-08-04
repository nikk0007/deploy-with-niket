# ============================================================
# Topic: while-else — Password Verification with 3 Retries
# ============================================================

print("=== Password Verification ===")

correct_password = "DeployWithNiket"

max_retries = 3
attempt = 1

while attempt <= max_retries:
    password = input(f"Attempt {attempt}: Enter password: ")

    if password == correct_password:
        print("Login successful!")
        break

    print("Incorrect password.")
    attempt += 1

else:
    print("Maximum retry limit reached.")
    print("Your account has been temporarily locked.")

print()