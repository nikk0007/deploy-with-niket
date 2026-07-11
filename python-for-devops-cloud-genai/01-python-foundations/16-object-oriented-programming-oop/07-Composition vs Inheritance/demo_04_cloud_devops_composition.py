# demo_04_cloud_devops_composition.py
# ============================================================
# VIDEO DEMO — Part 7
# Show: Composition in cloud automation and DevOps tooling
# CloudManager, Kubernetes model, CI/CD Pipeline
# ============================================================


# ===========================================================
# EXAMPLE 1: CloudManager — composed from service managers
# ===========================================================

class EC2Manager:
    def create(self, instance_type, region):
        return f"[EC2] Created {instance_type} in {region}"

    def terminate(self, instance_id):
        return f"[EC2] Terminated {instance_id}"

    def list(self):
        return ["i-0abc123", "i-0def456"]


class S3Manager:
    def create_bucket(self, name, region):
        return f"[S3] Created bucket '{name}' in {region}"

    def upload(self, bucket, key, data):
        return f"[S3] Uploaded '{key}' to '{bucket}'"


class IAMManager:
    def create_role(self, name, policy):
        return f"[IAM] Created role '{name}' with policy '{policy}'"

    def attach_policy(self, role, policy):
        return f"[IAM] Attached '{policy}' to '{role}'"


class LambdaManager:
    def deploy(self, function_name, runtime, handler):
        return f"[Lambda] Deployed '{function_name}' ({runtime}/{handler})"


class CloudManager:
    """CloudManager HAS service managers — it is not any one of them"""

    def __init__(self, ec2, s3, iam, lambda_):
        self.ec2 = ec2
        self.s3 = s3
        self.iam = iam
        self.lambda_ = lambda_

    def provision_web_stack(self, config):
        results = []
        results.append(self.ec2.create(config["instance_type"], config["region"]))
        results.append(self.s3.create_bucket(config["bucket_name"], config["region"]))
        results.append(self.iam.create_role(config["role_name"], "WebPolicy"))
        return results

    def deploy_serverless(self, config):
        results = []
        results.append(self.iam.create_role(config["role_name"], "LambdaPolicy"))
        results.append(self.lambda_.deploy(config["function_name"], "python3.12", "handler.main"))
        results.append(self.s3.create_bucket(config["artifact_bucket"], config["region"]))
        return results


print("=== CloudManager — Composition ===")
cloud = CloudManager(
    ec2=EC2Manager(),
    s3=S3Manager(),
    iam=IAMManager(),
    lambda_=LambdaManager()
)

web_config = {
    "instance_type": "t3.medium",
    "region": "ap-south-1",
    "bucket_name": "my-web-assets",
    "role_name": "WebServerRole"
}

for result in cloud.provision_web_stack(web_config):
    print(result)


# ===========================================================
# EXAMPLE 2: CI/CD Pipeline — composed from Step objects
# ===========================================================

class Step:
    """Base class for all pipeline steps"""
    def execute(self, context):
        raise NotImplementedError


class SourceStep(Step):
    def execute(self, context):
        context["source"] = "cloned from git@github.com/org/repo"
        print("[Source] Code cloned.")
        return context


class BuildStep(Step):
    def execute(self, context):
        context["artifact"] = "app.jar"
        print("[Build] Artifact built: app.jar")
        return context


class TestStep(Step):
    def execute(self, context):
        context["tests"] = "passed (47/47)"
        print("[Test] All tests passed.")
        return context


class DockerBuildStep(Step):
    def execute(self, context):
        context["image"] = "myorg/app:latest"
        print("[Docker] Image built: myorg/app:latest")
        return context


class DeployStep(Step):
    def __init__(self, environment):
        self.environment = environment

    def execute(self, context):
        print(f"[Deploy] Deploying {context.get('image', context.get('artifact'))} to {self.environment}")
        context["deployed"] = True
        return context


class Pipeline:
    """Pipeline HAS steps — it does not inherit from them"""

    def __init__(self, name, steps):
        self.name = name
        self.steps = steps

    def run(self):
        print(f"\n=== Pipeline: {self.name} ===")
        context = {}
        for step in self.steps:
            context = step.execute(context)
        print(f"Pipeline complete. Context: {context}")
        return context


# Standard pipeline
standard_pipeline = Pipeline(
    name="Standard CI/CD",
    steps=[
        SourceStep(),
        BuildStep(),
        TestStep(),
        DeployStep(environment="staging")
    ]
)
standard_pipeline.run()

# Container pipeline — just swap/add steps
container_pipeline = Pipeline(
    name="Container CI/CD",
    steps=[
        SourceStep(),
        BuildStep(),
        TestStep(),
        DockerBuildStep(),                      # new step added
        DeployStep(environment="production")    # same deploy, different env
    ]
)
container_pipeline.run()

# -------------------------------------------------------
# TEACH:
# Adding DockerBuildStep was one line.
# The Pipeline class never changed.
# This is composition — build systems from swappable parts.
# -------------------------------------------------------
