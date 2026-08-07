"""
else and finally blocks
"""

# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 1: else block — runs only when no exception occurs
# ─────────────────────────────────────────────────────────────────────────────

print("=== Example 1: else Block ===")

def load_config(filename):
    try:
        file = open(filename)
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("Config file not found.")

    else:
        print("Config loaded successfully.")


load_config("config.txt")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 2: finally block — always runs, success or failure
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 2: finally Block ===")

def load_servers(filename):
    try:
        file = open(filename)
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("Server list file not found.")

    finally:
        print("Attempted to read server list.")


load_servers("servers.txt")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 3: else and finally together
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 3: else and finally Together ===")

def read_deployment_config(filename):
    try:
        file = open(filename)
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("Deployment config not found.")

    else:
        print("Deployment config loaded. Starting deployment...")

    finally:
        print("Config read attempt complete.")


read_deployment_config("config.txt")