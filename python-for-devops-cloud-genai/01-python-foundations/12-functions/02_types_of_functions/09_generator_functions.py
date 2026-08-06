# ============================================================
# SECTION 9 — GENERATOR FUNCTIONS
# ============================================================

import time

print("=" * 55)
print("            GENERATOR FUNCTIONS")
print("=" * 55)


# ---- Problem: Loading all logs at once (Memory hog) ----

def read_all_error_logs_bad(log_entries):
    """BAD: Loads all matching logs into a list — memory intensive!"""
    result = []
    for entry in log_entries:
        if "ERROR" in entry:
            result.append(entry)
    return result   # Returns entire list at once

# ---- Solution: Generator function ----

def generate_logs():
    yield "INFO: Server started"
    yield "INFO: User logged in"
    yield "ERROR: Database connection failed"
    yield "INFO: Request completed"


# for log in generate_logs():
#     print(log)

log = generate_logs()
print(next(log))
print(next(log))
print(next(log))


# ---- Generator function with large dataset ----
print("\n📌 Simulating log generation with a generator function:")
def generate_logs_lazy():
    for i in range(1, 1000000): # Simulate a large number of log entries
        time.sleep(0.5)  # Simulate delay in log generation
        yield f"INFO: Processing request {i}"


for log in generate_logs_lazy():
    print(log)
    if "5" in log:
        break