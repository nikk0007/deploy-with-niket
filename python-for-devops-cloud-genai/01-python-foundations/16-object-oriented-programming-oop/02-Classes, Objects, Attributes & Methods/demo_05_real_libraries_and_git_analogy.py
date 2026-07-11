# demo_05_real_libraries_and_git_analogy.py
# ============================================================
# VIDEO DEMO — Part 7 & 8
# Show: real library snippets (boto3, Kubernetes client,
# LangChain, OpenAI SDK) + the GitRepository analogy class
# ============================================================

# -------------------------------------------------------
# NOTE FOR TEACHER:
# The library snippets below require real credentials/config
# and should NOT be run live. Show them as READ-ONLY code
# while pointing out: "object here, method there."
# -------------------------------------------------------


# ===========================================================
# BOTO3 — AWS SDK for Python
# ===========================================================
# pip install boto3

# import boto3
#
# ec2 = boto3.client("ec2")            # <-- ec2 is an OBJECT
#
# ec2.run_instances(                    # <-- METHOD
#     ImageId="ami-0abcdef1234567890",
#     InstanceType="t2.micro",
#     MinCount=1,
#     MaxCount=1
# )
# ec2.stop_instances(InstanceIds=["i-1234567890abcdef0"])   # <-- METHOD
# ec2.describe_instances()                                   # <-- METHOD


# ===========================================================
# KUBERNETES PYTHON CLIENT
# ===========================================================
# pip install kubernetes

# from kubernetes import client, config
#
# config.load_kube_config()
#
# k8s_client = client.CoreV1Api()       # <-- k8s_client is an OBJECT
#
# k8s_client.list_namespaced_pod(        # <-- METHOD
#     namespace="default"
# )


# ===========================================================
# LANGCHAIN
# ===========================================================
# pip install langchain langchain-openai

# from langchain_openai import ChatOpenAI
#
# llm = ChatOpenAI(model="gpt-4o")       # <-- llm is an OBJECT
#
# response = llm.invoke(                  # <-- METHOD
#     "Explain the difference between a Pod and a Deployment"
# )


# ===========================================================
# OPENAI SDK
# ===========================================================
# pip install openai

# from openai import OpenAI
#
# client = OpenAI()                       # <-- client is an OBJECT
#
# response = client.responses.create(      # <-- METHOD
#     model="gpt-4o",
#     input="Summarize this deployment log"
# )


# ===========================================================
# PATTERN RECOGNITION TABLE
# ===========================================================

libraries = {
    "boto3":              "ec2 = boto3.client('ec2')      → ec2.run_instances()",
    "Kubernetes Client":  "k8s_client = CoreV1Api()        → k8s_client.list_namespaced_pod()",
    "LangChain":          "llm = ChatOpenAI()              → llm.invoke()",
    "OpenAI SDK":         "client = OpenAI()               → client.responses.create()",
}

print("Same pattern in every real library:\n")
for library, example in libraries.items():
    print(f"  {library}")
    print(f"    {example}")
    print()


# ===========================================================
# THE GIT REPOSITORY ANALOGY — runnable, relatable example
# ===========================================================

class GitRepository:

    def __init__(self):
        self.name = ""
        self.remote_url = ""
        self.branch = ""
        self.visibility = ""

    def clone(self):
        print(f"Cloning repository: {self.name} from {self.remote_url}")

    def push(self):
        print(f"Pushing changes to {self.name} on branch {self.branch}")

    def pull(self):
        print(f"Pulling latest changes for {self.name} on branch {self.branch}")

    def commit(self, message):
        print(f"Committing to {self.name}: \"{message}\"")


print("=== Git Repository Demo ===")

infra_repo = GitRepository()
infra_repo.name = "terraform-aws-infra"
infra_repo.remote_url = "git@github.com:myorg/terraform-aws-infra.git"
infra_repo.branch = "main"
infra_repo.visibility = "private"

infra_repo.clone()
infra_repo.commit("Add VPC module for staging environment")
infra_repo.push()

print()

ml_repo = GitRepository()
ml_repo.name = "genai-inference-service"
ml_repo.remote_url = "git@github.com:myorg/genai-inference-service.git"
ml_repo.branch = "feature/streaming-responses"
ml_repo.visibility = "public"

ml_repo.clone()
ml_repo.pull()
ml_repo.commit("Add streaming support for chat completions")

# -------------------------------------------------------
# TEACH:
# infra_repo and ml_repo — same class, completely
# independent state (name, branch, URL) and shared behavior
# (clone, push, pull, commit).
#
# This is exactly what a class models:
# STATE (attributes) + BEHAVIOR (methods), bundled together.
# -------------------------------------------------------
