# demo_01_the_problem.py
# ============================================================
# VIDEO DEMO — Part 1
# Show: Python silently accepts invalid attribute values.
# This is the PROBLEM that encapsulation solves.
# Run this file live and show students: no errors at all.
# ============================================================

class KubernetesCluster:

    def __init__(self, name, region, node_count):
        self.name = name
        self.region = region
        self.node_count = node_count


# Create a valid production cluster
cluster = KubernetesCluster("production", "ap-south-1", 5)

print("--- Valid cluster ---")
print("Name:", cluster.name)
print("Region:", cluster.region)
print("Node Count:", cluster.node_count)


# -------------------------------------------------------
# Now write invalid values — Python accepts ALL of these
# -------------------------------------------------------

print("\n--- Assigning invalid values ---")

cluster.node_count = -10       # negative nodes — impossible
cluster.region = ""            # blank region — meaningless
cluster.version = "abcxyz"     # nonsense version string

print("node_count after:", cluster.node_count)   # -10  — accepted silently
print("region after:", cluster.region)           # ""   — accepted silently
print("version set to:", cluster.version)        # abcxyz — accepted silently

print("\nPython raised zero errors.")
print("The cluster object is now in an invalid state.")
print("Any code that uses this object next will behave unexpectedly.")

# -------------------------------------------------------
# PAUSE AND ASK:
# "Who should have stopped this from happening?"
# "The calling code? Or the cluster object itself?"
# Answer: The object. Always. That's encapsulation.
# -------------------------------------------------------
