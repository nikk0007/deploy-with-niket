# MULTIPLE RETURN PATTERNS

print("=== Pattern 1: status + data together ===")
# Don't just return data - return status alongside it, so the
# caller always knows whether the operation actually succeeded.


def fetch_ec2_instance_details(instance_id):
    if not instance_id:
        return None, "Invalid instance ID format"
    if instance_id == "i-terminated":
        return None, "Instance not found - may have been terminated"
    # simulated successful fetch
    details = {
        "instance_type": "t3.large",
        "state": "running",
        "region": "ap-south-1",
        "uptime_hours": 312
    }
    return details, "success"


details, status = fetch_ec2_instance_details("i-0abc123def456")
if status == "success":
    # details showing error as we have not checked if details is None before accessing its keys
    print(f"Instance type: {details['instance_type']} | State: {details['state']}")
else:
    print(f"Fetch failed: {status}")

details, status = fetch_ec2_instance_details("i-terminated")
if status == "success":
    print(f"Instance type: {details['instance_type']} | State: {details['state']}")
else:
    print(f"Fetch failed: {status}")


print()
print("=== Pattern 2: Multiple statistics from the same data ===")
# A function computes multiple values from the same input, and all those values are useful together.

def analyze_pipeline_run_times(durations_seconds):
    average = sum(durations_seconds) / len(durations_seconds)
    longest = max(durations_seconds)
    shortest = min(durations_seconds)
    success_count = len([d for d in durations_seconds if d > 0])
    failure_count = len([d for d in durations_seconds if d <= 0])
    return average, longest, shortest, success_count, failure_count

# These values naturally belong together because they are all statistics about the same pipeline execution data.
avg, longest, shortest, passed, failed = analyze_pipeline_run_times(
    [120, 95, -1, 140, 88, 110, -1, 132, 99, 105]
)
print(f"Average: {avg:.1f}s | Longest: {longest}s | Shortest: {shortest}s")
print(f"Successful runs: {passed} | Failed runs: {failed}")


print()
print("=== When to use multiple return vs a dictionary ===")
print("2-4 fixed, predictable values  -> multiple return (tuple unpacking)")
print("5+ values, or structure may change -> return a dictionary")

# Example of the dictionary style for a larger structure:
def get_server_info(server_name):
    return {
        "name": server_name,
        "ip": "10.0.1.25",
        "status": "Running",
        "cpu": 42,
        "memory": 68,
        "disk": 71,
        "region": "ap-south-1"
    }


server = get_server_info("web-server")

print(f"Name: {server['name']}")
print(f"Status: {server['status']}")
print(f"CPU: {server['cpu']}%")
print(f"Memory: {server['memory']}%")
print(f"Disk: {server['disk']}%")
