# ============================================================
# Topic: Infinite Loop — Bug vs Intentional Pattern
# ============================================================

# ---- THE PATTERN — intentional while True with break ----
# 'while True' is valid and professional — as long as you pair it with break.

print("=== Valid Pattern: while True with break ===")
print("(Using simulated input — no actual input() call)\n")

correct_api_key = "prod-92xy"

while True:
    entered_key = input("Enter deployment API key: ")
    if entered_key == correct_api_key:
        print("API key verified. Proceeding with deployment...")
        break
    print("Incorrect API key. Please try again.")

