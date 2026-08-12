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
