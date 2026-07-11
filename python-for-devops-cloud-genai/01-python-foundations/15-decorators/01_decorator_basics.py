"""
Python Decorators - The Basics
Real world use case: wrapping an IRCTC-style ticket booking function
with "before" and "after" behavior, without touching the function itself
"""

from functools import wraps


def booking_wrapper(func):
    @wraps(func)
    def wrapper():
        print("Opening IRCTC booking session...")
        func()
        print("Booking session closed.")
    return wrapper


@booking_wrapper
def book_train_ticket():
    print("Ticket booked: Delhi to Jaipur, Shatabdi Express")


book_train_ticket()

# functools.wraps preserves the original function's identity.
# Without @wraps, this would print "wrapper" instead of "book_train_ticket"
print(book_train_ticket.__name__)
