"""
DEMO 1: Required vs Optional Fields | Default Values | Type Hints |
        Automatic Type Conversion

Use case: Booking a train ticket on IRCTC + recharging your Delhi Metro
(DTC) smart card. Both are things every Indian has done at 2 AM in a
Tatkal window or at a metro gate with a dying card.

Run this file directly:  python 01_required_optional_defaults_type_hints.py
"""

from typing import Optional
from pydantic import BaseModel, ValidationError


# ---------------------------------------------------------------------------
# 1. REQUIRED vs OPTIONAL FIELDS
# ---------------------------------------------------------------------------
# Rule of thumb:
#   - A field with NO default value            -> REQUIRED
#   - A field with a default value (or Optional with a default) -> OPTIONAL
#
# Just writing `Optional[str]` alone does NOT make a field optional in
# Pydantic v2 unless you also give it a default (commonly None).

class TrainTicketBooking(BaseModel):
    pnr: str                                  # required - no default given
    passenger_name: str                       # required - no default given
    age: int                                  # required
    seat_preference: Optional[str] = None     # optional - default is None
    berth_type: str = "No Preference"         # optional - plain default, no Optional[] needed


# A valid booking - only required fields supplied, optional ones fall back
booking_1 = TrainTicketBooking(
    pnr="8421093456",
    passenger_name="Rohit Sharma",
    age=29,
)
print("Booking 1:", booking_1)
print("  -> berth_type used the default:", booking_1.berth_type)

# A valid booking - overriding the optional fields
booking_2 = TrainTicketBooking(
    pnr="8421093457",
    passenger_name="Ananya Iyer",
    age=34,
    seat_preference="Window",
    berth_type="Lower",
)
print("Booking 2:", booking_2)

# Forgetting a REQUIRED field raises a ValidationError immediately
try:
    TrainTicketBooking(passenger_name="Missing PNR and Age")
except ValidationError as e:
    print("\nBooking 3 failed as expected. Pydantic tells you exactly what's missing:")
    print(e)


# ---------------------------------------------------------------------------
# 2. TYPE HINTS THAT ACTUALLY DO SOMETHING (unlike plain Python)
# ---------------------------------------------------------------------------
# In normal Python, `age: int` is just a hint for your editor - Python will
# happily let you assign a string to it. Pydantic turns that same hint into
# a real runtime check.

class PlainPythonPassenger:
    def __init__(self, age: int):
        self.age = age

plain = PlainPythonPassenger(age="not even a number")   # no error, Python doesn't care
print("\nPlain Python class accepted garbage silently:", plain.age)

try:
    TrainTicketBooking(
        pnr="8421093458",
        passenger_name="Vikram Nair",
        age="not even a number",
    )
except ValidationError as e:
    print("\nPydantic refused to accept garbage for `age`:")
    print(e)


# ---------------------------------------------------------------------------
# 3. AUTOMATIC TYPE CONVERSION (a.k.a. type coercion)
# ---------------------------------------------------------------------------
# If the incoming value can be safely converted to the declared type,
# Pydantic converts it for you. This is extremely common because data
# arriving from forms, query params, JSON, or environment variables is
# almost always strings.

class MetroCardRecharge(BaseModel):
    card_number: str
    recharge_amount: int
    auto_topup_enabled: bool = False


# Notice: recharge_amount and auto_topup_enabled arrive as STRINGS below,
# exactly like they would from an HTML form or a query parameter.
recharge = MetroCardRecharge(
    card_number="DMRC-5599221",
    recharge_amount="500",       # string "500" -> becomes int 500
    auto_topup_enabled="true",   # string "true" -> becomes bool True
)
print("\nMetro recharge (after auto-conversion):", recharge)
print("  -> type of recharge_amount:", type(recharge.recharge_amount))
print("  -> type of auto_topup_enabled:", type(recharge.auto_topup_enabled))

# Conversion has limits - it only converts when it is SAFE and unambiguous.
try:
    MetroCardRecharge(card_number="DMRC-5599222", recharge_amount="five hundred")
except ValidationError as e:
    print("\nCan't convert 'five hundred' to an int, so validation fails:")
    print(e)
