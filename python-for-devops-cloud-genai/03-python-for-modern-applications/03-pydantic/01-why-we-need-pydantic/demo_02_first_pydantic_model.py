# demo_02_first_pydantic_model.py
# ============================================================
# VIDEO DEMO — Parts 6 & 7
# Show: Building the first Pydantic model step by step.
# EC2LaunchConfig as the main example.
# ============================================================

from pydantic import BaseModel


# -------------------------------------------------------
# STEP 1: Define the model — inherit from BaseModel
# -------------------------------------------------------

class EC2LaunchConfig(BaseModel):
    instance_type: str      # required — no default
    region: str             # required — no default
    count: int              # required — no default
    spot: bool = False      # optional — has default value


# -------------------------------------------------------
# STEP 2: Create a valid object — direct field values
# -------------------------------------------------------

print("=== Step 2: Valid object, direct values ===\n")

config1 = EC2LaunchConfig(
    instance_type="t3.medium",
    region="ap-south-1",
    count=3,
    spot=True
)

print(config1)
print()

# Access individual fields
print("Accessing individual fields:")
print(f"  instance_type : {config1.instance_type}")
print(f"  region        : {config1.region}")
print(f"  count         : {config1.count}")
print(f"  spot          : {config1.spot}")


# -------------------------------------------------------
# STEP 3: Create from dictionary — ALWAYS use **
# -------------------------------------------------------

print("\n=== Step 3: Create from dictionary using ** ===\n")

data = {
    "instance_type": "t3.large",
    "region": "us-east-1",
    "count": 5,
    "spot": False
}

config2 = EC2LaunchConfig(**data)   # ✅ correct: unpack dict
print("Created from dict (** unpacking):")
print(config2)


# -------------------------------------------------------
# STEP 4: Show what happens without ** (wrong way)
# -------------------------------------------------------

print("\n=== Step 4: WRONG — passing dict without ** ===\n")

try:
    config3 = EC2LaunchConfig(data)   # ❌ wrong: dict as one argument
except Exception as e:
    print(f"Error: {e}")
    print("This is why we ALWAYS use **data to unpack.")


# -------------------------------------------------------
# STEP 5: Default value in action — spot not passed
# -------------------------------------------------------

print("\n=== Step 5: Default value — spot not required ===\n")

config4 = EC2LaunchConfig(
    instance_type="t2.micro",
    region="ap-south-1",
    count=1
    # spot not passed — uses default False
)

print(config4)
print(f"spot (default): {config4.spot}")   # False — default applied


# -------------------------------------------------------
# STEP 6: Missing required field — error immediately
# -------------------------------------------------------

print("\n=== Step 6: Missing required field ===\n")

from pydantic import ValidationError

try:
    config5 = EC2LaunchConfig(
        instance_type="t3.medium"
        # region, count missing
    )
except ValidationError as e:
    print("ValidationError — missing required fields:")
    print(e)
