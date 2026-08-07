# demo_01_the_problem_without_pydantic.py
# ============================================================
# VIDEO DEMO — Part 1 & 2
# Show: Python silently accepts wrong-type data.
# This is the PROBLEM Pydantic solves.
# Run this file and show students: no errors, but wrong behavior.
# ============================================================

# -------------------------------------------------------
# SCENARIO 1: EC2 Launcher — wrong argument order
# Python accepts it. Disaster follows silently.
# -------------------------------------------------------

def launch_ec2_instances(instance_type: str, region: str, count: int):
    """Simulate launching EC2 instances."""
    print(f"Launching {count} x {instance_type} in region: {region}")
    print(f"  instance_type type → {type(instance_type)}")
    print(f"  region type        → {type(region)}")
    print(f"  count type         → {type(count)}")


print("=== EC2 Launcher — Argument Order Bug ===\n")

# Correct call
print("Correct call:")
launch_ec2_instances("t3.medium", "ap-south-1", 3)

print()

# WRONG call — two strings swapped
# Python: no error. Function runs. Wrong result.
print("WRONG call (args swapped — Python says nothing):")
launch_ec2_instances("ap-south-1", "t3.medium", 3)

# -------------------------------------------------------
# PAUSE AND ASK:
# "Did Python raise any error?"
# "No. It ran perfectly."
# "But 'ap-south-1' is now the instance_type."
# "And 't3.medium' is now the region."
# "In production this means wrong infra. Found at 2 AM."
# -------------------------------------------------------

print()

# -------------------------------------------------------
# SCENARIO 2: Kubernetes scale — wrong type for replicas
# -------------------------------------------------------

def scale_k8s_deployment(service_name: str, replicas: int, namespace: str):
    """Simulate scaling a Kubernetes deployment."""
    print(f"Scaling {service_name} to {replicas} replicas in {namespace}")
    total = replicas * 2   # imagine this calculation downstream
    print(f"  Total pods expected: {total}")


print("=== K8s Scaler — Wrong Type Bug ===\n")

# replicas passed as string by mistake — maybe from a JSON config
print("replicas as string '3':")
try:
    scale_k8s_deployment("payments-api", "3", "production")  # "3" * 2 = "33" in Python!
except Exception as e:
    print(f"Error: {e}")

print()

# -------------------------------------------------------
# SCENARIO 3: LLM Config dict — wrong types, no checking
# -------------------------------------------------------

print("=== LLM Config Dict — Silent Wrong Types ===\n")

# This could come from a config file loaded as strings
llm_config = {
    "model_name": "gpt-4o",
    "temperature": "0.7",    # string, should be float
    "max_tokens": "1024",    # string, should be int
    "streaming": "true"      # string, should be bool
}

print("Config loaded (all values are strings from config file):")
for k, v in llm_config.items():
    print(f"  {k}: {v!r} (type: {type(v).__name__})")

print()
print("Python has no way to enforce these should be float, int, bool.")
print("Your code might work. Or it might silently misbehave.")
print("Pydantic fixes all three scenarios above.")
