# SET (set)
# Scenario: deduplicating IPs, and comparing deployed vs allowed regions.

deployed_regions = {"ap-south-1", "us-east-1", "eu-west-1"}
allowed_regions = {"ap-south-1", "us-east-1", "ap-southeast-1"}

print(f"Deployed Regions : {deployed_regions}")
print(f"Allowed Regions  : {allowed_regions}")

# Sets only store UNIQUE values - duplicates are silently dropped.
my_set = {1, 2, 2, 3, 3, 3}
print(f"Unique values after removing duplicates : {my_set}")

# ---------------------------------------------------------------
# Set operations - real power
# ---------------------------------------------------------------

print(f"Union (all regions)                    : {deployed_regions | allowed_regions}")

print(f"Intersection (common regions)          : {deployed_regions & allowed_regions}")

print(f"Difference (deployed but NOT allowed)  : {deployed_regions - allowed_regions}")

print(f"Symmetric Difference (only in one set) : {deployed_regions ^ allowed_regions}")

# ---------------------------------------------------------------
# Real use case: find unpatched servers
# ---------------------------------------------------------------

patched = {"server-01", "server-02", "server-03"}
all_servers = {"server-01", "server-02", "server-03", "server-04", "server-05"}

unpatched = all_servers - patched

print(f"Patched Servers   : {patched}")
print(f"All Servers       : {all_servers}")
print(f"Unpatched Servers : {unpatched}")
