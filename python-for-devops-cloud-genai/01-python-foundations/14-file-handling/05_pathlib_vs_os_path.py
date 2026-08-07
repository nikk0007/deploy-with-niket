"""
File Paths in Python

This demo shows:

1. Why hardcoded paths are bad
2. os.path.join()
3. os.path.exists()
4. pathlib.Path
5. mkdir()
6. glob()
"""

import os
import tempfile
import shutil
from pathlib import Path

# ============================================================
# Create a temporary project
# ============================================================

DEMO_DIR = tempfile.mkdtemp(prefix="python_paths_demo_")

configs_dir = os.path.join(DEMO_DIR, "configs")
logs_dir = os.path.join(DEMO_DIR, "logs")

os.makedirs(configs_dir)
os.makedirs(logs_dir)

# Create sample configuration files

with open(os.path.join(configs_dir, "app.yaml"), "w") as file:
    file.write("name: payment-service")

with open(os.path.join(configs_dir, "db.yaml"), "w") as file:
    file.write("database: postgres")

print(f"Demo directory: {DEMO_DIR}")

# ============================================================
# 1. Hardcoded Path (Bad)
# ============================================================

print("\n" + "=" * 60)
print("1. Hardcoded Paths")
print("=" * 60)

print("❌ Bad Example")
print('open("/home/deploy_with_niket/config.yaml")')

print("\nWhy?")
print("- May not exist on another computer")
print("- Docker containers use different paths")
print("- CI/CD runners use different paths")

# ============================================================
# 2. os.path
# ============================================================

print("\n" + "=" * 60)
print("2. os.path")
print("=" * 60)

config_file = os.path.join(configs_dir, "app.yaml")

print("Joined path:")
print(config_file)

if os.path.exists(config_file):
    print("Configuration file exists.")

# ============================================================
# 3. pathlib
# ============================================================

print("\n" + "=" * 60)
print("3. pathlib")
print("=" * 60)

config = Path(DEMO_DIR) / "configs" / "app.yaml"

print(f"Pathlib path: {config}")
print(f"Type of config: {type(config)}")

if config.exists():
    print("Configuration file exists.")

# ============================================================
# 4. mkdir()
# ============================================================

print("\n" + "=" * 60)
print("4. mkdir()")
print("=" * 60)

reports = Path(DEMO_DIR) / "reports"

reports.mkdir(exist_ok=True)
print(f"Reports directory created: {reports}")

# ============================================================
# 5. glob()
# ============================================================

print("\n" + "=" * 60)
print("5. glob()")
print("=" * 60)

print("YAML files found:")

for file in (Path(DEMO_DIR) / "configs").glob("*.yaml"):
    print(file.name)

# ============================================================
# Cleanup
# ============================================================

shutil.rmtree(DEMO_DIR)

print("\nCleanup complete.")