# -------------------------------------------------------
# STEP 1: WITHOUT a constructor — the repetition pain
# -------------------------------------------------------

class KubernetesClusterManual:
    pass


prod = KubernetesClusterManual()
prod.name = "Production"
prod.region = "Mumbai"
prod.node_count = 15

dev = KubernetesClusterManual()
dev.name = "Development"
dev.region = "Singapore"
dev.node_count = 3

print("--- Without Constructor ---")
print(prod.name, prod.region, prod.node_count)
print(dev.name, dev.region, dev.node_count)


# -------------------------------------------------------
# STEP 2: WITH __init__ — the constructor solves repetition
# -------------------------------------------------------

class KubernetesCluster:

    def __init__(self, name, region, node_count):
        self.name = name
        self.region = region
        self.node_count = node_count


prod2 = KubernetesCluster("Production", "Mumbai", 15)
dev2 = KubernetesCluster("Development", "Singapore", 3)

print("\n--- With Constructor (__init__) ---")
print(prod2.name, prod2.region, prod2.node_count)
print(dev2.name, dev2.region, dev2.node_count)

