# demo_03_instance_vs_class_variables.py
# ============================================================
# VIDEO DEMO — Part 5 & 6
# Show: instance variables are unique per object,
# class variables are shared by all objects
# ============================================================

class KubernetesCluster:

    # ---------------------------------------------------
    # CLASS VARIABLE — shared by every object of this class
    # ---------------------------------------------------
    supported_versions = ["1.31", "1.32", "1.33"]

    def __init__(self, name, node_count):
        # -----------------------------------------------
        # INSTANCE VARIABLES — unique to each object
        # -----------------------------------------------
        self.name = name
        self.node_count = node_count


# -------------------------------------------------------
# STEP 1: Create three objects — show instance variables differ
# -------------------------------------------------------

prod = KubernetesCluster("Production", 15)
dev = KubernetesCluster("Development", 3)
test = KubernetesCluster("Testing", 1)

print("--- Instance Variables (unique per object) ---")
print(f"prod -> name: {prod.name}, node_count: {prod.node_count}")
print(f"dev  -> name: {dev.name}, node_count: {dev.node_count}")
print(f"test -> name: {test.name}, node_count: {test.node_count}")


# -------------------------------------------------------
# STEP 2: Show class variable — same for every object
# -------------------------------------------------------

print("\n--- Class Variable (shared by every object) ---")
print("prod.supported_versions:", prod.supported_versions)
print("dev.supported_versions :", dev.supported_versions)
print("test.supported_versions:", test.supported_versions)

print("\nAre they literally the SAME list object?")
print("prod.supported_versions is dev.supported_versions:",
      prod.supported_versions is dev.supported_versions)


# -------------------------------------------------------
# STEP 3: Prove independence of instance variables
# -------------------------------------------------------

print("\n--- Changing prod.node_count ---")
prod.node_count = 20
print("prod.node_count:", prod.node_count)
print("dev.node_count :", dev.node_count, "(unaffected)")


# -------------------------------------------------------
# STEP 4: CAUTION — mutable class variables affect everyone
# This is one of the "common mistakes" to highlight
# -------------------------------------------------------

print("\n--- Mistake: mutating a class variable ---")
KubernetesCluster.supported_versions.append("1.34")

print("prod.supported_versions:", prod.supported_versions)
print("dev.supported_versions :", dev.supported_versions)
print("test.supported_versions:", test.supported_versions)

# -------------------------------------------------------
# TEACH:
# Adding "1.34" through the CLASS changed it for
# EVERY object — because there is only ONE shared list.
# This is exactly why class variables should hold
# constants/configuration, not mutable shared state
# that you expect to change per-object.
# -------------------------------------------------------
