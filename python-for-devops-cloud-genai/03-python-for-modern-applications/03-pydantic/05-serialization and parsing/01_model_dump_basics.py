"""
DEMO 1: model_dump() vs model_dump_json()

Use case: A Zomato-style food order just got placed. Before you store it,
log it, or email a receipt, you need to turn the Pydantic model into a
plain Python dictionary (for your own code) or a JSON string (for an API
response, a queue message, or a log line).

Run this file directly:  python 01_model_dump_basics.py
"""

from datetime import datetime
from typing import List
from pydantic import BaseModel


class OrderItem(BaseModel):
    item_name: str
    quantity: int
    price_per_unit: float


class FoodOrderReceipt(BaseModel):
    order_id: str
    customer_name: str
    items: List[OrderItem]
    total_amount: float
    placed_at: datetime
    is_paid: bool = False


receipt = FoodOrderReceipt(
    order_id="ZOM-90210",
    customer_name="Priya Menon",
    items=[
        OrderItem(item_name="Paneer Butter Masala", quantity=1, price_per_unit=249.0),
        OrderItem(item_name="Butter Naan", quantity=3, price_per_unit=40.0),
    ],
    total_amount=369.0,
    placed_at=datetime(2024, 3, 15, 20, 45, 0),
    is_paid=True,
)


# ---------------------------------------------------------------------------
# 1. Printing the model directly - readable for a human, but NOT a dict
#    and NOT valid JSON. Good for debugging, nothing else.
# ---------------------------------------------------------------------------
print("Printed directly (debug view only):")
print(receipt)


# ---------------------------------------------------------------------------
# 2. model_dump() - converts the model, and every nested model inside it,
#    into a plain Python dictionary. Use this when your OWN Python code
#    needs to work with the data (pass it to another function, store it
#    in a cache, loop over it, etc).
# ---------------------------------------------------------------------------
as_dict = receipt.model_dump()
print("\nmodel_dump() -> Python dict:")
print(as_dict)
print("  -> type:", type(as_dict))
print("  -> nested item is also a plain dict now:", type(as_dict["items"][0]))
print("  -> datetime became a real datetime object:", type(as_dict["placed_at"]))


# ---------------------------------------------------------------------------
# 3. model_dump_json() - converts the model directly into a JSON-encoded
#    STRING. Use this when the data is LEAVING Python - an API response
#    body, a message queue payload, a line written to a log file.
# ---------------------------------------------------------------------------
as_json = receipt.model_dump_json()
print("\nmodel_dump_json() -> JSON string:")
print(as_json)
print("  -> type:", type(as_json))

# Notice: no configuration was needed to turn `placed_at` into valid JSON.
# Pydantic serializes datetime to ISO-8601 format automatically.
import json
parsed_back = json.loads(as_json)
print("  -> datetime inside the JSON string:", parsed_back["placed_at"])


# ---------------------------------------------------------------------------
# The one-line rule to remember:
#   model_dump()       -> Python dict   -> stays inside Python
#   model_dump_json()  -> JSON string   -> leaves Python (API, queue, file)
# ---------------------------------------------------------------------------
