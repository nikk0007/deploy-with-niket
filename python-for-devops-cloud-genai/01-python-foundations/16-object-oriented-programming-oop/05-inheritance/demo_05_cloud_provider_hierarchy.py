# demo_05_cloud_provider_hierarchy.py
# ============================================================
# VIDEO DEMO — Part 8
# Show: Same inheritance pattern applied to Cloud providers
# Reinforces that this is not just an AI concept
# ============================================================

class CloudProvider:

    def __init__(self, account_id, region):
        self.account_id = account_id
        self.region = region

    def authenticate(self):
        print(f"Authenticating to {self.region} with account {self.account_id}...")

    def list_regions(self):
        print(f"Listing available regions for this provider...")

    def get_account_info(self):
        print(f"Account ID: {self.account_id} | Region: {self.region}")


class AWS(CloudProvider):

    def __init__(self, account_id, region, access_key):
        super().__init__(account_id, region)
        self.access_key = access_key

    def create_ec2(self, instance_type):
        print(f"Creating EC2 [{instance_type}] in {self.region}...")

    def create_s3_bucket(self, bucket_name):
        print(f"Creating S3 bucket '{bucket_name}'...")


class Azure(CloudProvider):

    def __init__(self, account_id, region, subscription_id):
        super().__init__(account_id, region)
        self.subscription_id = subscription_id

    def create_vm(self, vm_size):
        print(f"Creating Azure VM [{vm_size}] in {self.region}...")


class GCP(CloudProvider):

    def __init__(self, account_id, region, project_id):
        super().__init__(account_id, region)
        self.project_id = project_id

    def create_compute_engine(self, machine_type):
        print(f"Creating GCP Compute Engine [{machine_type}] in {self.region}...")


# -------------------------------------------------------
# Show inheritance + unique methods for each provider
# -------------------------------------------------------

print("=== AWS ===")
aws = AWS("123456789012", "ap-south-1", "AKIAIOSFODNN7EXAMPLE")
aws.authenticate()                          # inherited from CloudProvider
aws.get_account_info()                      # inherited
aws.create_ec2("t3.medium")                 # AWS-specific
aws.create_s3_bucket("my-deployment-logs")  # AWS-specific

print("\n=== Azure ===")
azure = Azure("azure-account-01", "eastus", "sub-12345")
azure.authenticate()                        # inherited
azure.list_regions()                        # inherited
azure.create_vm("Standard_D4s_v3")         # Azure-specific

print("\n=== GCP ===")
gcp = GCP("gcp-account-01", "asia-south1", "my-gcp-project")
gcp.authenticate()                          # inherited
gcp.get_account_info()                      # inherited
gcp.create_compute_engine("n2-standard-4")  # GCP-specific

# -------------------------------------------------------
# Does AWS have create_vm? No.
# -------------------------------------------------------

print("\n=== Cross-provider check ===")
try:
    aws.create_vm("Standard_D4s_v3")
except AttributeError as e:
    print("AWS.create_vm() →", e)
    print("(create_vm belongs only to Azure, not AWS)")

# -------------------------------------------------------
# TEACH:
# authenticate() — common to all providers → parent class
# list_regions() — common to all → parent class
# create_ec2(), create_vm(), create_compute_engine() → child classes
#
# Same design pattern as LLM hierarchy.
# Parent holds what is shared. Children hold what is specific.
# -------------------------------------------------------
