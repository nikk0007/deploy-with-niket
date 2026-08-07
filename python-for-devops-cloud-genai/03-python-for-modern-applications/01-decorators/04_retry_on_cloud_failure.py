"""
Python Decorators - Real World DevOps/Cloud Use Case: Retry on Failure
A cloud API call (like an S3 upload) can fail transiently due to
throttling. This decorator retries automatically with a growing delay,
instead of every caller writing its own retry loop.
"""

import time
from functools import wraps


def retry_on_failure(max_attempts=3, base_delay_seconds=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 1
            while attempt <= max_attempts:
                try:
                    return func(*args, **kwargs)
                except ConnectionError as e:
                    if attempt == max_attempts:
                        print(f"Giving up after {max_attempts} attempts: {e}")
                        raise
                    delay = base_delay_seconds * attempt
                    print(f"Attempt {attempt} failed ({e}), retrying in {delay}s...")
                    time.sleep(delay)
                    attempt += 1
        return wrapper
    return decorator


# Simulates a flaky upload that fails twice before succeeding
_upload_attempts = {"count": 0}


@retry_on_failure(max_attempts=3, base_delay_seconds=0)
def upload_to_s3(bucket, file_name):
    _upload_attempts["count"] += 1
    if _upload_attempts["count"] < 3:
        raise ConnectionError("S3 request throttled")
    print(f"Uploaded '{file_name}' to bucket '{bucket}' successfully")
    return True


upload_to_s3("technova-build-artifacts", "release-v2.3.1.zip")
