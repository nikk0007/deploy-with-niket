"""
Python Decorators - Handling Function Arguments
Real world use case: a metro card recharge function that takes its own
arguments; the decorator must accept *args and **kwargs to stay generic
"""

from functools import wraps


def confirm_transaction(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Verifying transaction details...")
        result = func(*args, **kwargs)
        print("Transaction confirmed.")
        return result
    return wrapper


@confirm_transaction
def recharge_metro_card(card_id, amount, mode="UPI"):
    print(f"Recharging card {card_id} with Rs.{amount} via {mode}")
    return {"card_id": card_id, "new_balance": amount}


response = recharge_metro_card("METRO-8842", 500, mode="UPI")
print(response)
