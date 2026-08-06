# ============================================================
# SECTION 4 — LAMBDA + HIGHER-ORDER FUNCTIONS
# ============================================================

print("=" * 55)
print("  LAMBDA + HIGHER-ORDER FUNCTIONS")
print("=" * 55)

# ---- LAMBDA FUNCTIONS ----

# filter() — Select only running pods
pods = [
    {"name": "api-pod-1",    "status": "Running"},
    {"name": "db-pod-1",     "status": "Pending"},
    {"name": "cache-pod-1",  "status": "Running"},
    {"name": "worker-pod-1", "status": "CrashLoopBackOff"},
]

print("\n📌 filter() + lambda — Running pods only:")
running_pods = list(filter(lambda pod: pod["status"] == "Running", pods))
for pod in running_pods:
    print(f"  ✅ {pod['name']} — {pod['status']}")

print("\n📌 filter() + lambda — Pods NOT Running (for alert):")
unhealthy_pods = list(filter(lambda pod: pod["status"] != "Running", pods))
for pod in unhealthy_pods:
    print(f"  🔴 {pod['name']} — {pod['status']}")


# sorted() with lambda — Sort instances by CPU usage
instances = [
    {"id": "i-001", "cpu": 75},
    {"id": "i-002", "cpu": 45},
    {"id": "i-003", "cpu": 90},
    {"id": "i-004", "cpu": 30},
]
print("\n📌 sorted() + lambda — Instances sorted by CPU (ascending):")
sorted_asc = sorted(instances, key=lambda x: x["cpu"])
for inst in sorted_asc:
    print(f"  {inst['id']} → {inst['cpu']}%")

print("\n📌 sorted() + lambda — Sorted by CPU (descending — highest load first):")
sorted_desc = sorted(instances, key=lambda x: x["cpu"], reverse=True)
for inst in sorted_desc:
    print(f"  {inst['id']} → {inst['cpu']}%")


# ---- HIGHER-ORDER FUNCTIONS ----

print("\n" + "=" * 55)
print("  HIGHER-ORDER FUNCTIONS")
print("=" * 55)

# A function that takes another function as an argument
def execute_with_retry(func, retries=3):
    """Execute a function with automatic retry on failure."""
    for attempt in range(1, retries + 1):
        try:
            print(f"  Attempt {attempt}/{retries}...")
            return func()
        except Exception as e:
            print(f"  ❌ Failed: {e}")
    print("  ⛔ All attempts exhausted. Giving up.")
    return None


def fetch_aws_token():
    """Simulates a flaky AWS token endpoint."""
    raise ConnectionError("AWS endpoint unreachable")


print("\n📌 execute_with_retry() — Higher-order function:")
result = execute_with_retry(fetch_aws_token, retries=3)
print(f"  Result: {result}")

print("\n✅ Higher-Order Functions = Functions that accept functions as arguments or return functions.")
print("✅ They form the foundation of decorators")
