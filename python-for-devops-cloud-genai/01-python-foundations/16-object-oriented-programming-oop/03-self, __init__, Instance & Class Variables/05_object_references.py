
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
# "How many objects exist?"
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
# SEPARATE objects
# -------------------------------------------------------

print("\n--- Creating a genuinely SEPARATE object ---")
cluster3 = KubernetesCluster("staging")
cluster4 = KubernetesCluster("staging")   # different object, same data

print("cluster3 is cluster4:", cluster3 is cluster4)
cluster4.name = "qa"
print("cluster3.name:", cluster3.name, "(unaffected, because it's a different object)")
print("cluster4.name:", cluster4.name)
