"""
raise and Custom Exceptions
"""


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 1: raise — manually triggering an exception
# ─────────────────────────────────────────────────────────────────────────────

print("=== Example 1: raise ===")

def set_replicas(count):
    if count <= 0:
        raise ValueError("Replica count must be greater than zero.")
    print(f"Replicas set to {count}")


try:
    set_replicas(0)
except ValueError as e:
    print(f"Invalid input: {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 2: Custom Exception
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 2: Custom Exception ===")

class InvalidRegionError(Exception):
    pass


def deploy(region):
    supported = ["ap-south-1", "us-east-1", "eu-west-1"]

    if region not in supported:
        raise InvalidRegionError(f"Region '{region}' is not supported.")

    print(f"Deploying to {region}...")


try:
    deploy("mars-east-1")
except InvalidRegionError as e:
    print(f"Deployment failed: {e}")


# ─────────────────────────────────────────────────────────────────────────────
# EXAMPLE 3: Custom Exception Hierarchy
# ─────────────────────────────────────────────────────────────────────────────

print("\n=== Example 3: Custom Exception Hierarchy ===")

class InfraError(Exception):
    pass                         # base class — all infra errors inherit from this

class QuotaExceededError(InfraError):
    pass                         # specific — raised when VM limit is breached

class NetworkError(InfraError):
    pass                         # specific — raised when VPC/network is missing


def provision_vm(region, count):
    if count > 5:
        raise QuotaExceededError(f"Cannot provision {count} VMs. Limit is 5.")

    if region == "ap-south-1":
        raise NetworkError(f"No VPC configured for region '{region}'.")

    print(f"Provisioned {count} VM(s) in {region}.")


try:
    provision_vm("ap-south-1", count=2)
except QuotaExceededError as e:
    print(f"Quota error: {e}")
except NetworkError as e:
    print(f"Network error: {e}")
except InfraError as e:
    print(f"General infra error: {e}")   # fallback for any other InfraError
