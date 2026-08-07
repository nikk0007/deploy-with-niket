"""
Reading Files — Four Strategies

This demo shows:

1. read()      → Entire file as one string
2. readline()  → Read one line at a time
3. readlines() → Read all lines into a list
4. for loop    → Recommended for large files
"""

import os
import tempfile
import shutil

# ============================================================
# Create a temporary directory and sample log file
# ============================================================

DEMO_DIR = tempfile.mkdtemp(prefix="python_file_demo_")

log_file = os.path.join(DEMO_DIR, "application.log")

with open(log_file, "w") as file:
    file.write(
"""INFO: Server started
INFO: Database connected
WARNING: High CPU usage
ERROR: Connection failed
INFO: Request completed
"""
    )

print(f"Demo file: {log_file}")

# ============================================================
# STRATEGY 1 — read()
# ============================================================

print("\n" + "=" * 60)
print("STRATEGY 1: read()")
print("=" * 60)

with open(log_file, "r") as file:
    content = file.read()

print(content)

print(f"Type returned: {type(content)}")

print("\nBest for:")
print("- Small configuration files")
print("- YAML files")
print("- JSON files")
print("- Prompt templates")

print("\n⚠️ Avoid using read() for very large files.")
print("It loads the entire file into memory.")

# ============================================================
# STRATEGY 2 — readline()
# ============================================================

print("\n" + "=" * 60)
print("STRATEGY 2: readline()")
print("=" * 60)

with open(log_file, "r") as file:

    first_line = file.readline()
    second_line = file.readline()

print("First line:")
print(first_line.strip())

print("\nSecond line:")
print(second_line.strip())

print("\nBest for:")
print("- Reading one line at a time")
print("- Stop reading as soon as you find what you need")

# ============================================================
# STRATEGY 3 — readlines()
# ============================================================

print("\n" + "=" * 60)
print("STRATEGY 3: readlines()")
print("=" * 60)

with open(log_file, "r") as file:
    lines = file.readlines()

print(lines)

print(f"\nType returned: {type(lines)}")
print(f"Total lines: {len(lines)}")

print("\nFirst line:")
print(lines[0].strip())

print("\nLast line:")
print(lines[-1].strip())

print("\nBest for:")
print("- Small files")
print("- When you need index-based access")

print("\n⚠️ readlines() loads all lines into memory.")

# ============================================================
# STRATEGY 4 — for loop (Recommended)
# ============================================================

print("\n" + "=" * 60)
print("STRATEGY 4: for loop (Recommended)")
print("=" * 60)

with open(log_file, "r") as file:

    for line in file:
        print(line.strip())

print("\nBest for:")
print("- Large log files")
print("- CSV files")
print("- Application logs")
print("- Any production file processing")

print("\n✅ Python reads one line at a time.")
print("✅ Memory-efficient.")
print("✅ This is the most common approach in real projects.")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)

print("read()")
print("  • Returns the entire file as one string")
print("  • Best for small files")

print("\nreadline()")
print("  • Returns one line at a time")
print("  • Good when you may stop reading early")

print("\nreadlines()")
print("  • Returns a list of all lines")
print("  • Best for small files")

print("\nfor line in file")
print("  • Reads one line at a time")
print("  • Most memory-efficient")
print("  • Recommended for production code")

# ============================================================
# Cleanup
# ============================================================

shutil.rmtree(DEMO_DIR)

print("\nCleanup complete.")
print("Demo finished.")