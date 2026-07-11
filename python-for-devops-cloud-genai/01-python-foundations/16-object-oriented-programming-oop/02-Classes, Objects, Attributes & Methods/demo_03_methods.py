# demo_03_methods.py
# ============================================================
# VIDEO DEMO — Part 4
# Show: "Methods are actions an object can perform"
# Continue building on the same KubernetesCluster class
# ============================================================

class KubernetesCluster:

    def __init__(self):
        self.name = ""
        self.region = ""
        self.node_count = 0
        self.version = ""

    # -----------------------------------------------------
    # These are METHODS — actions this object can perform
    # -----------------------------------------------------

    def scale(self):
        print(f"Scaling cluster: {self.name}")

    def restart(self):
        print(f"Restarting cluster: {self.name}")

    def delete(self):
        print(f"Deleting cluster: {self.name}")

    def upgrade(self):
        print(f"Upgrading cluster: {self.name} to a newer version")


# -------------------------------------------------------
# Create an object and assign attributes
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


# -------------------------------------------------------
# Call methods — notice how natural this reads
# -------------------------------------------------------

print("--- Operating on Production ---")
prod.scale()
prod.restart()
prod.upgrade()

print("\n--- Operating on Development ---")
dev.scale()
dev.delete()

# -------------------------------------------------------
# TEACH:
# prod.scale() reads like "production, scale yourself"
# Each object calls methods independently
# Methods often use the object's own attributes (self.name)
# even though we are not explaining "self" in depth yet
# -------------------------------------------------------
