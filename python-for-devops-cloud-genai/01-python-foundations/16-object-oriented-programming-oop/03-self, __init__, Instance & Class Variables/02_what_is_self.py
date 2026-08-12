
class KubernetesCluster:

    def __init__(self, name, region):
        self.name = name
        self.region = region

    def start(self):
        print(f"Starting cluster: {self.name} in {self.region}")


prod = KubernetesCluster("Production", "Mumbai")
dev = KubernetesCluster("Development", "Singapore")


# -------------------------------------------------------
# STEP 1: The "normal" way everyone writes it
# -------------------------------------------------------

print("--- Normal way: prod.start() ---")
prod.start()

print("\n--- Normal way: dev.start() ---")
dev.start()



print("\n--- What Python ACTUALLY does behind the scenes ---")

KubernetesCluster.start(prod)   # <-- same as prod.start()
KubernetesCluster.start(dev)    # <-- same as dev.start()

