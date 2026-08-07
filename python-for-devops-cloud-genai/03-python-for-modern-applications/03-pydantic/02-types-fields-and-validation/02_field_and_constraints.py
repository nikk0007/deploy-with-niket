"""
DEMO 2: The Field() function and validation constraints
        (gt, ge, lt, le, min_length, max_length, pattern, description, examples)

Use case: Placing a food order on a Zomato-style app. A restaurant backend
needs to reject a bad order (negative quantity, empty item name, invalid
phone number) BEFORE it ever touches the database.

Run this file directly:  python 02_field_and_constraints.py
"""

from pydantic import BaseModel, Field, ValidationError


class FoodOrderItem(BaseModel):
    # `...` (Ellipsis) as the first positional value to Field() means
    # "this field is required, there is no default".
    item_name: str = Field(
        ...,
        min_length=2,
        max_length=60,
        description="Name of the dish being ordered",
        examples=["Paneer Butter Masala"],
    )

    # gt = greater than, le = less than or equal to
    quantity: int = Field(
        ...,
        gt=0,
        le=20,
        description="How many units of this item (max 20 per item, per order)",
    )

    # ge = greater than or equal to
    price_per_unit: float = Field(
        ...,
        ge=10.0,
        description="Price of a single unit, in rupees",
    )


class Customer(BaseModel):
    name: str = Field(..., min_length=3, max_length=40)

    # NOTE for anyone coming from Pydantic v1 tutorials: the `regex=` argument
    # was REMOVED in Pydantic v2. The correct keyword is now `pattern`.
    # Old (v1, will crash on v2):  Field(..., regex=r"^\d{10}$")
    # Correct (v2):                Field(..., pattern=r"^\d{10}$")
    phone_number: str = Field(
        ...,
        pattern=r"^[6-9]\d{9}$",   # a simple check for a 10-digit Indian mobile number
        description="10-digit Indian mobile number, must start with 6-9",
    )


class DeliveryRating(BaseModel):
    # A rating between 1 and 5, inclusive on both ends -> ge / le
    stars: int = Field(..., ge=1, le=5, description="Star rating for the delivery")

    # A short review, capped so nobody writes an essay in a 5-star popup
    review_text: str = Field(default="", max_length=280)


# ---------------------------------------------------------------------------
# Valid data - everything passes
# ---------------------------------------------------------------------------
item = FoodOrderItem(item_name="Paneer Butter Masala", quantity=2, price_per_unit=249.0)
customer = Customer(name="Priya Menon", phone_number="9876543210")
rating = DeliveryRating(stars=5, review_text="Reached faster than my patience lasted.")

print("Item:", item)
print("Customer:", customer)
print("Rating:", rating)


# ---------------------------------------------------------------------------
# Invalid data - each one violates exactly one constraint
# ---------------------------------------------------------------------------
bad_inputs = [
    ("quantity too high (le=20)", lambda: FoodOrderItem(item_name="Butter Naan", quantity=50, price_per_unit=40)),
    ("price below minimum (ge=10.0)", lambda: FoodOrderItem(item_name="Water Bottle", quantity=1, price_per_unit=2)),
    ("item_name too short (min_length=2)", lambda: FoodOrderItem(item_name="X", quantity=1, price_per_unit=99)),
    ("phone number fails pattern", lambda: Customer(name="Arjun Rao", phone_number="12345")),
    ("stars above allowed range (le=5)", lambda: DeliveryRating(stars=7)),
]

print("\n--- Now triggering one validation failure at a time ---")
for label, builder in bad_inputs:
    try:
        builder()
        print(f"[UNEXPECTED] {label}: this should have failed but didn't")
    except ValidationError as e:
        first_error = e.errors()[0]
        print(f"[OK] {label} -> {first_error['msg']}")


# ---------------------------------------------------------------------------
# Bonus: FoodOrderItem.model_json_schema() shows why `description` and
# `examples` matter - they end up documenting your API automatically.
# This is exactly what tools like FastAPI use to auto-generate API docs.
# ---------------------------------------------------------------------------
import json
print("\nAuto-generated JSON schema for FoodOrderItem (this is what powers API docs):")
print(json.dumps(FoodOrderItem.model_json_schema(), indent=2))
