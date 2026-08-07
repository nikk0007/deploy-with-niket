"""
raise and Custom Exceptions — Real World
Use Case: Cloud Infrastructure Provisioning Tool
"""

# ─────────────────────────────────────────────────────────────────────────────
# PART 1: Custom Exception Hierarchy
# ─────────────────────────────────────────────────────────────────────────────

class InfraError(Exception):
    """Base class — catch this to handle ANY infra error."""
    pass


class RegionUnavailableError(InfraError):
    """Raised when the region is not supported."""
    pass


class QuotaExceededError(InfraError):
    """Raised when VM count would exceed the region limit."""
    pass


class NetworkConfigError(InfraError):
    """Raised when no VPC is configured for the region."""
    pass


class StorageLimitError(InfraError):
    """Raised when requested storage exceeds the maximum allowed."""
    pass


# ─────────────────────────────────────────────────────────────────────────────
# PART 2: Simulated Infrastructure State
# ─────────────────────────────────────────────────────────────────────────────

SUPPORTED_REGIONS = ["us-east-1", "eu-west-1", "ap-south-1"]

REGION_VM_STATE = {
    "us-east-1":  {"current": 18, "limit": 20},
    "eu-west-1":  {"current": 5,  "limit": 20},
    "ap-south-1": {"current": 19, "limit": 20},
}

AVAILABLE_VPCS = {
    "us-east-1": "vpc-abc123",
    "eu-west-1": "vpc-def456",
    # ap-south-1 intentionally missing — to demo NetworkConfigError
}

MAX_STORAGE_GB = 1000


# ─────────────────────────────────────────────────────────────────────────────
# PART 3: Validation Functions
# ─────────────────────────────────────────────────────────────────────────────

def validate_region(region):
    if region not in SUPPORTED_REGIONS:
        raise RegionUnavailableError(
            f"Region '{region}' is not supported. "
            f"Supported: {SUPPORTED_REGIONS}"
        )


def validate_quota(region, count):
    state   = REGION_VM_STATE.get(region, {})
    current = state.get("current", 0)
    limit   = state.get("limit", 20)

    if current + count > limit:
        raise QuotaExceededError(
            f"Cannot provision {count} VM(s) in '{region}'. "
            f"Current: {current}, Limit: {limit}."
        )


def validate_network(region):
    if region not in AVAILABLE_VPCS:
        raise NetworkConfigError(
            f"No VPC configured for region '{region}'. "
            f"Create a VPC before provisioning."
        )


def validate_storage(storage_gb):
    if storage_gb > MAX_STORAGE_GB:
        raise StorageLimitError(
            f"Storage {storage_gb} GB exceeds maximum allowed: {MAX_STORAGE_GB} GB."
        )


# ─────────────────────────────────────────────────────────────────────────────
# PART 4: Main Provisioning Function
# ─────────────────────────────────────────────────────────────────────────────

def provision_vm(region, count, storage_gb):
    validate_region(region)
    validate_quota(region, count)
    validate_network(region)
    validate_storage(storage_gb)

    print(f"Provisioned {count} VM(s) in '{region}' with {storage_gb} GB storage.")


# ─────────────────────────────────────────────────────────────────────────────
# PART 5: Test All Scenarios
# ─────────────────────────────────────────────────────────────────────────────

def run(description, region, count, storage_gb):
    print(f"\n--- {description} ---")
    try:
        provision_vm(region, count, storage_gb)

    except RegionUnavailableError as e:
        print(f"Region error: {e}")

    except QuotaExceededError as e:
        print(f"Quota error: {e}")

    except NetworkConfigError as e:
        print(f"Network error: {e}")

    except StorageLimitError as e:
        print(f"Storage error: {e}")

    except InfraError as e:
        print(f"General infra error: {e}")   # fallback for any other InfraError


# ─────────────────────────────────────────────────────────────────────────────
# Run all scenarios
# ─────────────────────────────────────────────────────────────────────────────

print("=" * 60)
print("DEMO 04: raise and Custom Exceptions")
print("=" * 60)

run("SUCCESS",                region="us-east-1",  count=1, storage_gb=100)
run("FAIL: Invalid region",   region="mars-east-1",count=1, storage_gb=100)
run("FAIL: Quota exceeded",   region="ap-south-1", count=5, storage_gb=100)
run("FAIL: No VPC",           region="ap-south-1", count=1, storage_gb=100)
run("FAIL: Storage too large", region="us-east-1", count=1, storage_gb=1500)