"""
DEMO 2: model_validate() vs model_validate_json()

Use case: An IRCTC-style train status tracker receives updates from an
external source. Sometimes that update arrives as a Python dict (already
parsed by a library like `requests`), and sometimes it arrives as a raw
JSON string (straight from a webhook body or a message queue).

Run this file directly:  python 02_model_validate_and_json.py
"""

from datetime import datetime
from pydantic import BaseModel, ValidationError


class TrainStatusUpdate(BaseModel):
    train_number: str
    current_station: str
    delay_minutes: int
    updated_at: datetime


# ---------------------------------------------------------------------------
# 1. model_validate() - builds a model from a Python object that already
#    looks like a dict (e.g. `response.json()` from the `requests` library,
#    or a document pulled from MongoDB).
# ---------------------------------------------------------------------------
raw_dict_from_api = {
    "train_number": "12951",
    "current_station": "Kota Junction",
    "delay_minutes": 12,
    "updated_at": "2024-03-15T09:20:00",
}

status_1 = TrainStatusUpdate.model_validate(raw_dict_from_api)
print("From a Python dict (model_validate):")
print(status_1)


# ---------------------------------------------------------------------------
# 2. model_validate_json() - builds a model DIRECTLY from a raw JSON
#    string. This skips a manual `json.loads()` step, and it is what you
#    reach for when handling a webhook payload or a queue message body.
# ---------------------------------------------------------------------------
raw_json_from_webhook = """
{
    "train_number": "12951",
    "current_station": "Vadodara Junction",
    "delay_minutes": 5,
    "updated_at": "2024-03-15T11:05:00"
}
"""

status_2 = TrainStatusUpdate.model_validate_json(raw_json_from_webhook)
print("\nFrom a raw JSON string (model_validate_json):")
print(status_2)


# ---------------------------------------------------------------------------
# The rule to remember:
#   model_validate()       -> input is already a dict / dict-like object
#   model_validate_json()  -> input is a raw JSON string (no manual parsing needed)
#
# Both are the safe replacement for doing `TrainStatusUpdate(**some_dict)`
# directly, especially when `some_dict` is coming from OUTSIDE your code.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 3. Why this matters: external data is never guaranteed to be clean.
#    A webhook can send a broken payload - a missing field, a typo, a
#    wrong type. model_validate_json() catches it before it corrupts
#    your database.
# ---------------------------------------------------------------------------
broken_webhook_payload = """
{
    "train_number": "12951",
    "current_station": "Surat",
    "delay_minutes": "quite a lot",
    "updated_at": "2024-03-15T13:00:00"
}
"""

print("\n--- Simulating a malformed webhook payload ---")
try:
    TrainStatusUpdate.model_validate_json(broken_webhook_payload)
except ValidationError as e:
    print("Rejected before it ever touched the database:")
    print(e)
