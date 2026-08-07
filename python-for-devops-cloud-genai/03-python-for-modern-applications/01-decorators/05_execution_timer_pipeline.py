"""
Python Decorators - Real World DevOps/Cloud Use Case: Execution Timer
Measures how long a deployment or pipeline step takes to run,
without adding timing code inside every single function
"""

import time
from functools import wraps


def track_execution_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start
        print(f"'{func.__name__}' completed in {duration:.3f} seconds")
        return result
    return wrapper


@track_execution_time
def run_terraform_apply(environment):
    print(f"Applying terraform changes for '{environment}' environment...")
    time.sleep(0.3)  # simulates infra provisioning time
    print("Terraform apply completed.")


run_terraform_apply("staging")
