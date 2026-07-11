# demo_05_object_references.py
# ============================================================
# VIDEO DEMO — Part 8
# Show: assignment does NOT copy an object,
# it creates a second reference to the SAME object
# ============================================================

class KubernetesCluster:

    def __init__(self, name):
        self.name = name


# -------------------------------------------------------
# STEP 1: Create one object, assign it to a second variable
# -------------------------------------------------------

cluster1 = KubernetesCluster("prod")
cluster2 = cluster1

print("--- Before any change ---")
print("cluster1.name:", cluster1.name)
print("cluster2.name:", cluster2.name)


# -------------------------------------------------------
# STEP 2: Ask the audience — "How many objects exist?"
# Most will guess 2. Let's prove it's actually 1.
# -------------------------------------------------------

print("\nAre cluster1 and cluster2 the SAME object?")
print("cluster1 is cluster2:", cluster1 is cluster2)

print("\nMemory addresses:")
print("id(cluster1):", id(cluster1))
print("id(cluster2):", id(cluster2))


# -------------------------------------------------------
# STEP 3: Change cluster2 — watch cluster1 change too
# -------------------------------------------------------

print("\n--- Changing cluster2.name to 'dev' ---")
cluster2.name = "dev"

print("cluster1.name:", cluster1.name)   # also changes!
print("cluster2.name:", cluster2.name)

# -------------------------------------------------------
# TEACH:
# cluster1 and cluster2 are TWO VARIABLES pointing to
# ONE SAME OBJECT in memory.
#
# Python variables store REFERENCES, not copies.
#
# This is like sharing a Google Doc link with a colleague —
# you both have different links, but it's the SAME document.
# Edit it from either link, and both see the same content.
# -------------------------------------------------------


# -------------------------------------------------------
# BONUS: Show what an ACTUAL copy looks like (for contrast)
# -------------------------------------------------------

print("\n--- Creating a genuinely SEPARATE object ---")
cluster3 = KubernetesCluster("staging")
cluster4 = KubernetesCluster("staging")   # different object, same data

print("cluster3 is cluster4:", cluster3 is cluster4)
cluster4.name = "qa"
print("cluster3.name:", cluster3.name, "(unaffected, because it's a different object)")
print("cluster4.name:", cluster4.name)
