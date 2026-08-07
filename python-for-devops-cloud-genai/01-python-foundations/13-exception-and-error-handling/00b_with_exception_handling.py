"""
00b_with_exception_handling
"""

# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 1: Division By Zero
# ─────────────────────────────────────────────────────────────────────────────

print("=== Example 1 ===")

try:
    cpu = 80
    servers = 0
    average = cpu / servers
    print(average)
except ZeroDivisionError as e:
    print(f"Error: Cannot divide by zero — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 2: List Index Out of Range
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 2 ===")

try:
    servers = ["web", "db", "cache"]
    print(servers[5])
except IndexError as e:
    print(f"Error: Index does not exist — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 3: Dictionary Key Not Found
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 3 ===")

try:
    instance = {
        "name": "web-server",
        "cpu": 45
    }
    print(instance["memory"])
except KeyError as e:
    print(f"Error: Key not found in dictionary — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 4: File Not Found
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 4 ===")

try:
    with open("config.yaml") as file:
        print(file.read())
except FileNotFoundError as e:
    print(f"Error: File does not exist — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 5: Invalid Type Conversion
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 5 ===")

try:
    cpu = int("abc")
    print(cpu)
except ValueError as e:
    print(f"Error: Cannot convert value — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 6: Type Mismatch in Operation
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 6 ===")

try:
    cpu = 80
    print(cpu + " %")
except TypeError as e:
    print(f"Error: Incompatible types in operation — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 7: Attribute on None
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 7 ===")

try:
    server = None
    print(server.upper())
except AttributeError as e:
    print(f"Error: Cannot call method on None — {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 8: Module Not Found
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 8 ===")

try:
    import boto33
except ModuleNotFoundError as e:
    print(f"Error: Module not installed — {e}")