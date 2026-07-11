"""
Python Decorators - Real World DevOps/Cloud Use Case: Caching Expensive Calls
Looking up AWS instance pricing is a slow, repeated call in many
cost-estimation scripts. Cache identical lookups instead of
hitting the pricing API every single time.
"""

import time
from functools import wraps


def cache_result(func):
    cache = {}

    @wraps(func)
    def wrapper(*args):
        if args in cache:
            print(f"Cache hit for {args}")
            return cache[args]
        print(f"Cache miss for {args}, fetching fresh data...")
        result = func(*args)
        cache[args] = result
        return result
    return wrapper


@cache_result
def get_instance_hourly_price(instance_type, region):
    time.sleep(0.2)  # simulates a slow pricing API call
    pricing_table = {
        ("t3.medium", "ap-south-1"): 0.0416,
        ("m5.large", "ap-south-1"): 0.096,
    }
    return pricing_table.get((instance_type, region), 0.0)


print(get_instance_hourly_price("t3.medium", "ap-south-1"))
print(get_instance_hourly_price("t3.medium", "ap-south-1"))  # served from cache
print(get_instance_hourly_price("m5.large", "ap-south-1"))
