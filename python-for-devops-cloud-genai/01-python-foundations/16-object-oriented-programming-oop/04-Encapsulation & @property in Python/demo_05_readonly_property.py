# demo_05_readonly_property.py
# ============================================================
# VIDEO DEMO — Part 7 Extension
# Show: @property WITHOUT a setter = read-only attribute
# Also shows computed properties — derived from other attributes
# ============================================================

class KubernetesCluster:

    def __init__(self, name, region, node_count, vcpus_per_node=4):
        self.name = name
        self._region = region
        self._node_count = node_count
        self._vcpus_per_node = vcpus_per_node

    @property
    def node_count(self):
        return self._node_count

    @node_count.setter
    def node_count(self, value):
        if value <= 0:
            raise ValueError("node_count must be positive")
        self._node_count = value

    # ---------------------------------------------------
    # READ-ONLY property — no setter defined
    # Computed from node_count * vcpus_per_node
    # ---------------------------------------------------

    @property
    def total_vcpus(self):
        return self._node_count * self._vcpus_per_node

    # ---------------------------------------------------
    # READ-ONLY property — cluster_id derived from name+region
    # ---------------------------------------------------

    @property
    def cluster_id(self):
        return f"{self.name}-{self._region}"


cluster = KubernetesCluster("production", "ap-south-1", 5)

print("--- Reading computed properties ---")
print("node_count    :", cluster.node_count)
print("total_vcpus   :", cluster.total_vcpus)    # 5 * 4 = 20
print("cluster_id    :", cluster.cluster_id)

# ---------------------------------------------------
# Scale up and see computed property update automatically
# ---------------------------------------------------

cluster.node_count = 10
print("\nAfter scaling to 10 nodes:")
print("node_count   :", cluster.node_count)
print("total_vcpus  :", cluster.total_vcpus)     # 10 * 4 = 40 — auto updated

# ---------------------------------------------------
# Try to write to a read-only property
# ---------------------------------------------------

print("\n--- Trying to write to read-only property ---")
try:
    cluster.total_vcpus = 100
except AttributeError as e:
    print("AttributeError:", e)
    print("(No setter defined — this property is intentionally read-only)")

# -------------------------------------------------------
# TEACH:
# Properties without a setter are naturally read-only.
# Computed properties (derived values) are a clean use case —
# they stay in sync automatically because they are calculated
# on demand from the source data, not stored separately.
# -------------------------------------------------------
