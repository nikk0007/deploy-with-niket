"""
Encoding and flush()

This demo shows:

1. encoding="utf-8" → Write Unicode text safely
2. flush()          → Write buffered data to disk immediately
"""

import os
import tempfile
import shutil
import time

# ============================================================
# Create a temporary folder
# ============================================================

DEMO_DIR = tempfile.mkdtemp(prefix="python_file_demo_")

demo_file = os.path.join(DEMO_DIR, "deployment_report.txt")

print(f"Demo file: {demo_file}")

# ============================================================
# PART 1 — encoding="utf-8"
# ============================================================

print("\n" + "=" * 60)
print("PART 1: encoding='utf-8'")
print("=" * 60)

report = """
Deployment Report

✅ Deployment completed successfully.
⚠️ CPU usage is above 80%.
❌ One pod is in CrashLoopBackOff.
"""

with open(demo_file, "w", encoding="utf-8") as file:
    file.write(report)

print("Report written successfully.\n")

with open(demo_file, "r", encoding="utf-8") as file:
    print(file.read())

print("✅ Always use encoding='utf-8' when working with text files.")
print("It safely supports Unicode characters such as ✅ ⚠️ ❌.")

# ============================================================
# PART 2 — flush()
# ============================================================

print("\n" + "=" * 60)
print("PART 2: flush()")
print("=" * 60)

progress_file = os.path.join(DEMO_DIR, "migration.log")

with open(progress_file, "w", encoding="utf-8") as file:

    for step in range(1, 4):
        file.write(f"Step {step} completed\n")

        # Force Python to write buffered data immediately
        file.flush()

        print(f"Wrote: Step {step} completed")
        time.sleep(1)

print("\nContents of migration.log:\n")

with open(progress_file, "r", encoding="utf-8") as file:
    print(file.read())

print("✅ flush() immediately writes buffered data to disk.")
print("Useful for long-running scripts that continuously write logs.")

# ============================================================
# Cleanup
# ============================================================

shutil.rmtree(DEMO_DIR)

print("Cleanup complete.")
print("Demo finished.")