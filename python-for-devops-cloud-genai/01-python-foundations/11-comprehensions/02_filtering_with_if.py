# ============================================================
# Filtering with if
# Real-world scenario: Filter Kubernetes pods that are using
# too much memory
# ============================================================

pod_memory_mb = [120, 512, 980, 256, 1500, 64]
MEMORY_THRESHOLD = 500

# ── Normal loop ──

high_memory_pods = []

for memory_usage in pod_memory_mb:
    if memory_usage >= MEMORY_THRESHOLD:
        high_memory_pods.append(memory_usage)

print(high_memory_pods)
# Output: [512, 980, 1500]


# ── List comprehension ──

high_memory_pods = [ memory_usage for memory_usage in pod_memory_mb if memory_usage >= MEMORY_THRESHOLD]

print(high_memory_pods)
# Same output: [512, 980, 1500]

# Read it like English:
# "Give me memory_usage for every memory_usage in pod_memory_mb
# if memory_usage is greater than or equal to MEMORY_THRESHOLD."