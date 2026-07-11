# demo_04_practical_validations.py
# ============================================================
# VIDEO DEMO — Part 8
# Show: @property pattern applied to four real DevOps/AI examples
# ============================================================


# ===========================================================
# EXAMPLE 1: LLMClient — temperature validation
# OpenAI documented range: 0.0 to 2.0
# ===========================================================

class LLMClient:

    def __init__(self, model, temperature=1.0):
        self.model = model
        self._temperature = temperature

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if not (0.0 <= value <= 2.0):
            raise ValueError(
                f"temperature must be between 0.0 and 2.0. Got: {value}"
            )
        self._temperature = value


print("=== LLMClient — temperature ===")
client = LLMClient("gpt-4o", temperature=0.7)
print("Initial temperature:", client.temperature)

client.temperature = 1.5
print("Updated to 1.5:", client.temperature)

try:
    client.temperature = 5
except ValueError as e:
    print("ValueError:", e)


# ===========================================================
# EXAMPLE 2: EC2Manager — instance_type validation
# ===========================================================

class EC2Manager:

    VALID_TYPES = ["t3.micro", "t3.small", "t3.medium", "t3.large", "t3.xlarge"]

    def __init__(self, region, instance_type):
        self._region = region
        self._instance_type = instance_type

    @property
    def instance_type(self):
        return self._instance_type

    @instance_type.setter
    def instance_type(self, value):
        if value not in EC2Manager.VALID_TYPES:
            raise ValueError(
                f"instance_type '{value}' is not valid. "
                f"Choose from: {EC2Manager.VALID_TYPES}"
            )
        self._instance_type = value


print("\n=== EC2Manager — instance_type ===")
ec2 = EC2Manager("ap-south-1", "t3.micro")
print("Initial type:", ec2.instance_type)

ec2.instance_type = "t3.medium"
print("Updated to t3.medium:", ec2.instance_type)

try:
    ec2.instance_type = "xyz123"
except ValueError as e:
    print("ValueError:", e)


# ===========================================================
# EXAMPLE 3: CloudClient — region validation
# ===========================================================

class CloudClient:

    VALID_REGIONS = [
        "ap-south-1",
        "us-east-1",
        "eu-west-1",
        "ap-southeast-1",
        "us-west-2",
    ]

    def __init__(self, region):
        self._region = None
        self.region = region    # runs the setter at construction time too

    @property
    def region(self):
        return self._region

    @region.setter
    def region(self, value):
        if not value or value not in CloudClient.VALID_REGIONS:
            raise ValueError(
                f"region '{value}' is not valid. "
                f"Choose from: {CloudClient.VALID_REGIONS}"
            )
        self._region = value


print("\n=== CloudClient — region ===")
cloud = CloudClient("ap-south-1")
print("Initial region:", cloud.region)

cloud.region = "us-east-1"
print("Updated to us-east-1:", cloud.region)

try:
    cloud.region = "mars-central-1"
except ValueError as e:
    print("ValueError:", e)

try:
    cloud.region = ""
except ValueError as e:
    print("ValueError for empty string:", e)


# ===========================================================
# EXAMPLE 4: KubernetesCluster — node_count (full class)
# ===========================================================

class KubernetesCluster:

    VALID_VERSIONS = ["1.30", "1.31", "1.32", "1.33"]

    def __init__(self, name, region, node_count, version="1.32"):
        self.name = name
        self._region = None
        self._node_count = None
        self._version = None
        self.region = region          # triggers setter
        self.node_count = node_count  # triggers setter
        self.version = version        # triggers setter

    @property
    def node_count(self):
        return self._node_count

    @node_count.setter
    def node_count(self, value):
        if value <= 0:
            raise ValueError(f"node_count must be positive. Got: {value}")
        self._node_count = value

    @property
    def region(self):
        return self._region

    @region.setter
    def region(self, value):
        valid = ["ap-south-1", "us-east-1", "eu-west-1"]
        if value not in valid:
            raise ValueError(f"region must be one of {valid}")
        self._region = value

    @property
    def version(self):
        return self._version

    @version.setter
    def version(self, value):
        if value not in KubernetesCluster.VALID_VERSIONS:
            raise ValueError(
                f"version '{value}' is not supported. "
                f"Supported: {KubernetesCluster.VALID_VERSIONS}"
            )
        self._version = value

    def info(self):
        print(f"Cluster: {self.name} | Region: {self.region} "
              f"| Nodes: {self.node_count} | Version: {self.version}")


print("\n=== KubernetesCluster — full validation ===")
cluster = KubernetesCluster("production", "ap-south-1", 5)
cluster.info()

try:
    cluster.node_count = -10
except ValueError as e:
    print("ValueError:", e)

try:
    cluster.version = "abcxyz"
except ValueError as e:
    print("ValueError:", e)

cluster.node_count = 10
cluster.version = "1.33"
cluster.info()
