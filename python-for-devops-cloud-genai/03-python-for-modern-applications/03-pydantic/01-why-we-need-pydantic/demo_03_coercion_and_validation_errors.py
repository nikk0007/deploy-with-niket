# demo_03_coercion_and_validation_errors.py
# ============================================================
# VIDEO DEMO — Part 7 & 8
# Show: Pydantic's coercion behavior + reading ValidationError
# This is the most important behavioral demo in the video
# ============================================================

from pydantic import BaseModel, ValidationError


class EC2LaunchConfig(BaseModel):
    instance_type: str
    region: str
    count: int
    spot: bool


# -------------------------------------------------------
# PART A: COERCION — Pydantic converts when it can
# -------------------------------------------------------

print("=" * 60)
print("PART A: Coercion — Pydantic tries to convert for you")
print("=" * 60)

# ---- count as string that looks like a number ----
print("\n--- count: string '3' (should be int) ---")
c = EC2LaunchConfig(
    instance_type="t3.medium",
    region="ap-south-1",
    count="3",       # string "3" — Pydantic converts to int 3
    spot=False
)
print(f"count value : {c.count}")
print(f"count type  : {type(c.count)}")   # int — coerced!

# ---- spot as int 1 / 0 ----
print("\n--- spot: integer 1 (should be bool) ---")
c2 = EC2LaunchConfig(
    instance_type="t3.micro",
    region="us-east-1",
    count=2,
    spot=1           # int 1 — Pydantic converts to True
)
print(f"spot value : {c2.spot}")          # True
print(f"spot type  : {type(c2.spot)}")   # bool

# ---- spot as string "true" ----
print("\n--- spot: string 'true' (should be bool) ---")
c3 = EC2LaunchConfig(
    instance_type="t3.micro",
    region="us-east-1",
    count=1,
    spot="true"      # string "true" — Pydantic converts to True
)
print(f"spot value : {c3.spot}")          # True


# -------------------------------------------------------
# PART B: COERCION FAILS — Pydantic raises ValidationError
# -------------------------------------------------------

print("\n" + "=" * 60)
print("PART B: Coercion fails — ValidationError raised immediately")
print("=" * 60)

# ---- count cannot be "three" ----
print("\n--- count: 'three' (cannot convert to int) ---")
try:
    EC2LaunchConfig(
        instance_type="t3.medium",
        region="ap-south-1",
        count="three",    # cannot convert to int
        spot=False
    )
except ValidationError as e:
    print(e)

# ---- spot cannot be "maybe" ----
print("\n--- spot: 'maybe' (cannot convert to bool) ---")
try:
    EC2LaunchConfig(
        instance_type="t3.medium",
        region="ap-south-1",
        count=3,
        spot="maybe"     # cannot convert to bool
    )
except ValidationError as e:
    print(e)


# -------------------------------------------------------
# PART C: Real LLM Config — ValidationError for temperature
# -------------------------------------------------------

print("\n" + "=" * 60)
print("PART C: LLM Request Config — 'hot' is not a float")
print("=" * 60)


class LLMRequestConfig(BaseModel):
    model_name: str
    system_prompt: str
    temperature: float
    max_tokens: int


try:
    req = LLMRequestConfig(
        model_name="gpt-4o",
        system_prompt="You are a helpful DevOps assistant.",
        temperature="hot",    # ❌ cannot be a float
        max_tokens=1024
    )
except ValidationError as e:
    print("\nValidationError output:")
    print(e)
    print("\nThe error clearly tells you:")
    print("  - Which field: temperature")
    print("  - What was expected: float")
    print("  - What was provided: 'hot' (string)")
    print("  - Actionable: fix temperature to be a number like 0.7")


# -------------------------------------------------------
# PART D: Multiple errors in one shot
# -------------------------------------------------------

print("\n" + "=" * 60)
print("PART D: Multiple validation errors — all reported at once")
print("=" * 60)

try:
    bad_config = EC2LaunchConfig(
        instance_type=12345,    # int given for str — Pydantic coerces to "12345"
        region=None,            # ❌ None for required str field
        count="lots",           # ❌ cannot convert to int
        spot="unknown"          # ❌ cannot convert to bool
    )
except ValidationError as e:
    print(e)
    print("\nNote: Pydantic reports ALL errors at once — not just the first one.")
