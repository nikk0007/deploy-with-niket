# demo_01_class_vs_object.py
# ============================================================
# VIDEO DEMO — Part 2
# Show: "Class is a blueprint. Object is a real thing built from it."
# Do NOT explain syntax in depth — just show the idea visually.
# ============================================================

# -------------------------------------------------------
# STEP 1: Define the blueprint — the CLASS
# -------------------------------------------------------

class EC2Instance:
    pass


# -------------------------------------------------------
# STEP 2: Create three different OBJECTS from the same class
# -------------------------------------------------------

web = EC2Instance()
db = EC2Instance()
jenkins = EC2Instance()

print(web)
print(db)
print(jenkins)

# -------------------------------------------------------
# TEACH WHILE SHOWING OUTPUT:
# Notice three different memory addresses printed.
# Same class, but three SEPARATE objects.
# web, db, jenkins are not the same thing —
# they just came from the same blueprint.
# -------------------------------------------------------

print("\nAre they the same object?")
print("web is db:", web is db)
print("web is jenkins:", web is jenkins)

# -------------------------------------------------------
# PAUSE AND ASK:
# "If they all came from EC2Instance, why are they different?"
# "Think of a metro card vending machine —
#  one machine, but every card it prints is unique."
# -------------------------------------------------------
