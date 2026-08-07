import os
import json

# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 1: Real DevOps — Load Config Safely
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 1: Load Config Safely ===")

def load_config_safe(filename):
    try:
        with open(filename) as file:
            return file.read()

    except FileNotFoundError:
        print("Configuration file not found.")
        return None


result = load_config_safe("config.txt")
print(result)

# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 2: Parsing a JSON Environment Variable - Multiple Except Blocks
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 2: JSON Environment Variable ===")

raw_config = os.environ.get("SERVICE_CONFIG", None)

try:
    config = json.loads(raw_config)
    print(config)
except json.JSONDecodeError as e:
    print(f"Invalid JSON in SERVICE_CONFIG: {e}")
except TypeError as e:
    print(f"SERVICE_CONFIG is not set: {e}")