"""
Python Decorators - Decorators That Take Their Own Parameters (Decorator Factory)
Real world use case: a "repeat" decorator that resends a notification
a configurable number of times
"""

from functools import wraps


def repeat(times=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for attempt in range(1, times + 1):
                print(f"Attempt {attempt} of {times}")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(times=3)
def send_notification(user, message):
    print(f"Sending to {user}: {message}")


send_notification("Ananya", "Your Zomato order has been picked up")
