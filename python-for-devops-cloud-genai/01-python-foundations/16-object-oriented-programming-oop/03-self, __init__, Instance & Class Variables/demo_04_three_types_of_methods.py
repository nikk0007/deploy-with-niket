# demo_04_three_types_of_methods.py
# ============================================================
# VIDEO DEMO — Part 7
# Show: Instance Method vs Static Method vs Class Method
# Using a realistic EC2Manager example
# ============================================================

import os


class EC2Manager:

    VALID_REGIONS = ["ap-south-1", "us-east-1", "eu-west-1", "ap-southeast-1"]

    def __init__(self, region):
        self.region = region

    # ---------------------------------------------------
    # INSTANCE METHOD — needs self, operates on THIS object
    # ---------------------------------------------------
    def create(self):
        print(f"Creating EC2 instance in region: {self.region}")

    def stop(self):
        print(f"Stopping EC2 instance in region: {self.region}")

    # ---------------------------------------------------
    # STATIC METHOD — needs nothing, pure utility logic
    # ---------------------------------------------------
    @staticmethod
    def validate_region(region):
        return region in EC2Manager.VALID_REGIONS

    # ---------------------------------------------------
    # CLASS METHOD — receives the class itself (cls)
    # Used here as an alternate constructor
    # ---------------------------------------------------
    @classmethod
    def from_env(cls):
        region = os.environ.get("AWS_REGION", "ap-south-1")
        print(f"Reading region from environment: {region}")
        return cls(region)


# -------------------------------------------------------
# STEP 1: Instance method — needs an object first
# -------------------------------------------------------

print("--- Instance Method ---")
ec2 = EC2Manager("ap-south-1")
ec2.create()
ec2.stop()


# -------------------------------------------------------
# STEP 2: Static method — called directly on the class
# No object needed at all
# -------------------------------------------------------

print("\n--- Static Method ---")
print("Is ap-south-1 valid?", EC2Manager.validate_region("ap-south-1"))
print("Is mars-central-1 valid?", EC2Manager.validate_region("mars-central-1"))

# Can also be called on an object, but it still doesn't use self
print("Called via object:", ec2.validate_region("us-east-1"))


# -------------------------------------------------------
# STEP 3: Class method — alternate constructor
# -------------------------------------------------------

print("\n--- Class Method ---")
os.environ["AWS_REGION"] = "ap-southeast-1"   # simulate env variable
ec2_from_env = EC2Manager.from_env()
ec2_from_env.create()


# -------------------------------------------------------
# SUMMARY TABLE — print this for the slide
# -------------------------------------------------------

print("\n--- Summary ---")
print(f"{'Method Type':<12} | Receives")
print("-" * 26)
print(f"{'Instance':<12} | self")
print(f"{'Static':<12} | Nothing")
print(f"{'Class':<12} | cls")

# -------------------------------------------------------
# TEACH:
# ec2.create()                       -> instance method (self)
# EC2Manager.validate_region(...)    -> static method (nothing)
# EC2Manager.from_env()              -> class method (cls)
# -------------------------------------------------------
