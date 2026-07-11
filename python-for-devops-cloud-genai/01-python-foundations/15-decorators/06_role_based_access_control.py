"""
Python Decorators - Real World DevOps/Cloud Use Case: Role-Based Access Control
Only users with the right role should be able to run destructive
cloud operations, like terminating an EC2 instance
"""

from functools import wraps


class PermissionError(Exception):
    pass


def require_role(allowed_role):
    def decorator(func):
        @wraps(func)
        def wrapper(user_role, *args, **kwargs):
            if user_role != allowed_role:
                raise PermissionError(
                    f"'{func.__name__}' requires role '{allowed_role}', got '{user_role}'"
                )
            return func(user_role, *args, **kwargs)
        return wrapper
    return decorator


@require_role("admin")
def terminate_ec2_instance(user_role, instance_id):
    print(f"Terminating EC2 instance: {instance_id}")


# Allowed - admin role
terminate_ec2_instance("admin", "i-0af928cd")

# Blocked - uncomment to see the PermissionError
# terminate_ec2_instance("developer", "i-0af928cd")
