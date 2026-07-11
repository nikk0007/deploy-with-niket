# demo_01_constructor_problem_and_solution.py
# ============================================================
# VIDEO DEMO — Part 2 & 3
# Show: the repetition problem WITHOUT a constructor,
# then the same thing WITH __init__
# ============================================================

# -------------------------------------------------------
# STEP 1: WITHOUT a constructor — show the repetition pain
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
# PAUSE AND ASK:
# "Every time we create an object, we repeat these assignments.
#  What if we had 50 clusters? There must be a better way."
# -------------------------------------------------------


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

# -------------------------------------------------------
# TEACH:
# __init__ runs automatically the moment an object is created.
# One line instead of three. No repetition.
# Do NOT explain "self" deeply here — that's the next demo.
# -------------------------------------------------------
