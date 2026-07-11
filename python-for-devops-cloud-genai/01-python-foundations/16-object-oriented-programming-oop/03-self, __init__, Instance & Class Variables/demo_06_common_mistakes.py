# demo_06_common_mistakes.py
# ============================================================
# VIDEO DEMO — Common Beginner Mistakes
# Show these AFTER the main concepts — run each broken
# example ONE AT A TIME and show the actual error message
# ============================================================

# -------------------------------------------------------
# MISTAKE 1: Forgetting self in an instance method
# -------------------------------------------------------

print("=== Mistake 1: Forgetting self ===")


class EC2ManagerBroken:
    def create():          # ❌ missing self
        print("Creating EC2 instance...")


ec2 = EC2ManagerBroken()
try:
    ec2.create()
except TypeError as e:
    print("TypeError:", e)
    print("FIX: def create(self): -- Python always passes the")
    print("calling object automatically, so the method must accept it.")


# -------------------------------------------------------
# MISTAKE 2: Accessing instance variable without self
# -------------------------------------------------------

print("\n=== Mistake 2: Accessing variable without self ===")


class EC2ManagerBroken2:
    def __init__(self, region):
        self.region = region

    def show_region_wrong(self):
        try:
            print(region)          # ❌ NameError -- 'region' doesn't exist here
        except NameError as e:
            print("NameError:", e)
            print("FIX: print(self.region)  -- must access via self")

    def show_region_correct(self):
        print("Correct way ->", self.region)   # ✅


ec2b = EC2ManagerBroken2("ap-south-1")
ec2b.show_region_wrong()
ec2b.show_region_correct()


# -------------------------------------------------------
# MISTAKE 3: Treating mutable class variables like
# instance variables (already shown in demo_03, repeated
# here briefly as a focused, standalone example)
# -------------------------------------------------------

print("\n=== Mistake 3: Mutable class variable shared by all ===")


class Team:
    members = []   # ❌ class variable -- shared across ALL Team objects

    def add_member(self, name):
        self.members.append(name)   # this mutates the SHARED list


devops_team = Team()
ai_team = Team()

devops_team.add_member("Rohit")
ai_team.add_member("Priya")

print("devops_team.members:", devops_team.members)
print("ai_team.members:", ai_team.members)
print("Both show BOTH names -- because 'members' is a single shared list!")

print("\nFIX: define it inside __init__ instead, so each object gets its own list")


class TeamFixed:
    def __init__(self):
        self.members = []   # ✅ instance variable -- unique per object

    def add_member(self, name):
        self.members.append(name)


devops_team_fixed = TeamFixed()
ai_team_fixed = TeamFixed()

devops_team_fixed.add_member("Rohit")
ai_team_fixed.add_member("Priya")

print("devops_team_fixed.members:", devops_team_fixed.members)
print("ai_team_fixed.members:", ai_team_fixed.members)


# -------------------------------------------------------
# MISTAKE 4: Assuming assignment copies an object
# (already shown in demo_05, repeated briefly here)
# -------------------------------------------------------

print("\n=== Mistake 4: Assuming assignment copies an object ===")


class KubernetesCluster:
    def __init__(self, name):
        self.name = name


cluster1 = KubernetesCluster("prod")
cluster2 = cluster1
cluster2.name = "dev"

print("cluster1.name:", cluster1.name, "-- changed too! Same object, two variables.")
print("FIX: use copy.deepcopy() if you actually need a separate object.")
