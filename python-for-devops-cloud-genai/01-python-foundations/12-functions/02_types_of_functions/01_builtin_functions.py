# ============================================================
# SECTION 1 — BUILT-IN FUNCTIONS
# ============================================================

print("=" * 55)
print("  BUILT-IN FUNCTIONS — DevOps Examples")
print("=" * 55)

servers = ["web-01", "db-01", "cache-01", "api-01"]

# len() — Total number of servers
print("\n📌 len() — Total server count:")
print(len(servers))

# type() — Check the data type
print("\n📌 type() — Data type check:")
print(type(servers))

# sorted() — Sort alphabetically
print("\n📌 sorted() — Alphabetically sorted server list:")
print(sorted(servers))

# max() — Highest CPU usage
cpu_readings = [85, 72, 91, 60, 78]
print("\n📌 max() — Peak CPU usage (%):")
print(max(cpu_readings))

# min() — Lowest CPU usage
print("\n📌 min() — Lowest CPU usage (%):")
print(min(cpu_readings))

# sum() — Total memory usage
memory_usage_gb = [4.2, 8.0, 2.5, 6.1]
print("\n📌 sum() — Total memory used (GB):")
print(sum(memory_usage_gb))

# enumerate() — Iterate with an index
print("\n📌 enumerate() — Servers with index:")
for idx, server in enumerate(servers, start=1):
    print(f"  [{idx}] {server}")

# zip() — Pair two lists together
cpu_load = [85, 72, 91, 60]
print("\n📌 zip() — Server + CPU paired:")
for server, cpu in zip(servers, cpu_load):
    print(f"  {server} → {cpu}% CPU")
