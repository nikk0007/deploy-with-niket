# ============================================================
# Topic: while loop — Syntax & How It Works Step by Step
# ============================================================

# If the condition NEVER becomes False → infinite loop.
# The program never stops. This is a bug.

# ---- Basic while loop ----
print("=== Basic while loop ===")
count = 1
while count <= 5:
    print(f"Count is: {count}")
    print("other logic can go here...")
    count += 1          # REQUIRED: something must eventually make the condition False
print("Loop done.\n")

# ---- While with a boolean flag ----
print("=== while with boolean flag ===")
deployment_active = True
step = 0

while deployment_active:
    step += 1
    print(f"Deployment step {step} in progress...")
    if step == 3:
        deployment_active = False   # set flag to False to exit the loop
print("Deployment complete.\n")

# ---- for vs while — same output, different approach ----
print("=== for vs while — same result ===")
print("Using for:")
for i in range(1, 4):
    print(f"  Iteration {i}")

print("Using while:")
i = 1
while i <= 3:
    print(f"  Iteration {i}")
    i += 1


# Real World Example: A traffic spike hits production. The Auto Scaling Group needs to spin up 3 new instances to reach the target capacity.

print("=== Auto Scaling Group — Capacity Ramp-Up ===")

instances_needed = 3
instances_running = 0

while instances_running < instances_needed:
    instances_running += 1
    print(f"Spinning up instance #{instances_running}...")

print(f"Target capacity reached ({instances_needed} instances). Auto Scaling Group stable.\n")