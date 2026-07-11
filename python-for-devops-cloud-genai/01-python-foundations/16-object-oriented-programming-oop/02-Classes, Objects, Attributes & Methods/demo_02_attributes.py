# demo_02_attributes.py
# ============================================================
# VIDEO DEMO — Part 3
# Show: "Attributes are data that belong to a specific object"
# DO NOT explain __init__ or self in depth here — just say
# "ignore these for now, focus on the attribute names"
# ============================================================

class KubernetesCluster:

    def __init__(self):
        self.name = ""
        self.region = ""
        self.node_count = 0
        self.version = ""


# -------------------------------------------------------
# Create TWO different objects from the SAME class
# -------------------------------------------------------

prod = KubernetesCluster()
prod.name = "production"
prod.region = "Mumbai"
prod.node_count = 15
prod.version = "1.32"

dev = KubernetesCluster()
dev.name = "development"
dev.region = "Singapore"
dev.node_count = 3
dev.version = "1.31"


# -------------------------------------------------------
# Print both — notice the values are completely independent
# -------------------------------------------------------

print("--- Production Cluster ---")
print("Name       :", prod.name)
print("Region     :", prod.region)
print("Node Count :", prod.node_count)
print("Version    :", prod.version)

print("\n--- Development Cluster ---")
print("Name       :", dev.name)
print("Region     :", dev.region)
print("Node Count :", dev.node_count)
print("Version    :", dev.version)

# -------------------------------------------------------
# TEACH:
# Same class (KubernetesCluster)
# Different data (prod vs dev)
# Different objects
#
# Changing prod.name does NOT affect dev.name
# Each object has its own independent copy of attributes
# -------------------------------------------------------

print("\n--- Changing prod region ---")
prod.region = "Hyderabad"
print("New prod region:", prod.region)
print("dev region unaffected:", dev.region)
