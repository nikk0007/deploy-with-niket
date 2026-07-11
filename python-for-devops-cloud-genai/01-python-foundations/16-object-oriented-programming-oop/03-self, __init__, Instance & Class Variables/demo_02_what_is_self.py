# demo_02_what_is_self.py
# ============================================================
# VIDEO DEMO — Part 4 (THE MOST IMPORTANT DEMO IN THE VIDEO)
# Show: prod.start() is secretly KubernetesCluster.start(prod)
# This is the core "aha" moment of the entire video
# ============================================================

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


# -------------------------------------------------------
# STEP 2: THE BIG REVEAL
# Show that prod.start() is EXACTLY equivalent to
# calling the method directly on the class and
# passing the object manually as the first argument
# -------------------------------------------------------

print("\n--- What Python ACTUALLY does behind the scenes ---")

KubernetesCluster.start(prod)   # <-- same as prod.start()
KubernetesCluster.start(dev)    # <-- same as dev.start()

# -------------------------------------------------------
# TEACH (THIS IS THE KEY MOMENT):
#
#   prod.start()   is secretly   KubernetesCluster.start(prod)
#   dev.start()    is secretly   KubernetesCluster.start(dev)
#
# Whatever object is BEFORE the dot, Python passes it in
# automatically as the FIRST argument to the method.
#
# That first argument is what "self" receives.
#
# So self simply means:
#   "the object that called this method"
#
# Run this file and SHOW that both calling styles
# produce IDENTICAL output — that's the proof.
# -------------------------------------------------------
