# ============================================================
# SECTION 6 — RECURSIVE FUNCTIONS
# ============================================================

print("=" * 55)
print("  RECURSIVE FUNCTIONS")
print("=" * 55)

# ---- Basic Recursion — COUNTDOWN ----
def countdown(n):
    if n == 0:
        print("Blast off!")
        return
    print(n)
    countdown(n - 1)  # Recursive call

print("\n📌 countdown() — Recursive countdown:")
countdown(5)


