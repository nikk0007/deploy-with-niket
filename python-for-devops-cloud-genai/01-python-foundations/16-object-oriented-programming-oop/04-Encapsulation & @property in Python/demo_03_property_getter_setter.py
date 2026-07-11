# demo_03_property_getter_setter.py
# ============================================================
# VIDEO DEMO — Part 7 (THE CORE DEMO OF THIS VIDEO)
# Show: @property getter + setter with validation
# Use KubernetesCluster continuing from previous videos
# ============================================================

class KubernetesCluster:

    def __init__(self, name, region, node_count):
        self.name = name
        self.region = region
        self._node_count = node_count    # stored as _node_count internally

    # ---------------------------------------------------
    # GETTER — expose _node_count as a readable property
    # Looks like an attribute from outside, no parentheses
    # ---------------------------------------------------

    @property
    def node_count(self):
        return self._node_count

    # ---------------------------------------------------
    # SETTER — validate before writing to _node_count
    # Triggered automatically when: cluster.node_count = value
    # ---------------------------------------------------

    @node_count.setter
    def node_count(self, value):
        if value <= 0:
            raise ValueError(
                f"node_count must be a positive integer. Got: {value}"
            )
        self._node_count = value


cluster = KubernetesCluster("production", "ap-south-1", 5)

# -------------------------------------------------------
# STEP 1: Reading — looks exactly like an attribute
# -------------------------------------------------------

print("--- Reading node_count ---")
print("cluster.node_count:", cluster.node_count)   # no () needed
print("(Python secretly calls the getter function for us)")


# -------------------------------------------------------
# STEP 2: Valid write — passes the setter validation
# -------------------------------------------------------

print("\n--- Valid write: cluster.node_count = 10 ---")
cluster.node_count = 10
print("cluster.node_count:", cluster.node_count)


# -------------------------------------------------------
# STEP 3: Invalid write — setter rejects it immediately
# -------------------------------------------------------

print("\n--- Invalid write: cluster.node_count = -10 ---")
try:
    cluster.node_count = -10
except ValueError as e:
    print("ValueError caught:", e)

print("cluster.node_count is still:", cluster.node_count, "(unchanged)")


# -------------------------------------------------------
# STEP 4: Show the FLOW visually by printing step labels
# -------------------------------------------------------

print("\n--- Tracing the flow ---")


class KubernetesClusterVerbose:

    def __init__(self, node_count):
        self._node_count = node_count

    @property
    def node_count(self):
        print("  [getter called] returning:", self._node_count)
        return self._node_count

    @node_count.setter
    def node_count(self, value):
        print(f"  [setter called] received value: {value}")
        if value <= 0:
            print("  [validation FAILED] raising ValueError")
            raise ValueError("node_count must be positive")
        print("  [validation PASSED] updating _node_count")
        self._node_count = value


vc = KubernetesClusterVerbose(5)

print("\nReading:")
_ = vc.node_count

print("\nValid write (7):")
vc.node_count = 7

print("\nInvalid write (-3):")
try:
    vc.node_count = -3
except ValueError:
    pass

# -------------------------------------------------------
# TEACH:
# From outside: cluster.node_count reads and writes like a
# plain attribute. No parentheses. No method call syntax.
# Inside: the getter and setter run automatically.
# This is clean, Pythonic, and exactly how real libraries work.
# -------------------------------------------------------
