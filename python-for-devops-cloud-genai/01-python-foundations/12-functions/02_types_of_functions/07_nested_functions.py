# ============================================================
# SECTION 7 — NESTED FUNCTIONS & CLOSURES
# ============================================================

print("=" * 55)
print("  NESTED FUNCTIONS & CLOSURES")
print("=" * 55)


# ---- Helper Function ----

print("=" * 55)
print("  NESTED FUNCTIONS")
print("=" * 55)

def calculate_total(price):
    def add_tax(amount):
        return amount * 1.18

    return add_tax(price)


print(calculate_total(100))
print(calculate_total(250))

# ---- Password Validation ----

def validate_password(password):

    def has_min_length():
        return len(password) >= 8

    def has_digit():
        return any(ch.isdigit() for ch in password)

    return has_min_length() and has_digit()


print(validate_password("python"))
print(validate_password("python123"))