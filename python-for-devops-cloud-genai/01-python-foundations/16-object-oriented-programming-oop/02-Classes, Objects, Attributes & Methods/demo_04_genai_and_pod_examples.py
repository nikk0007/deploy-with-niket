# demo_04_genai_and_pod_examples.py
# ============================================================
# VIDEO DEMO — Part 5 & 6
# Show: OpenAI Client pattern (GenAI) + Kubernetes Pod
# Reinforces: Attributes + Methods pattern appears everywhere
# ============================================================

# ===========================================================
# EXAMPLE 1: OpenAI Client (GenAI)
# ===========================================================

class OpenAIClient:

    def __init__(self):
        self.api_key = ""
        self.model = ""
        self.temperature = 0.7
        self.timeout = 30

    def generate(self):
        print(f"Generating response using model: {self.model}")

    def embed(self):
        print(f"Creating embedding using model: {self.model}")

    def upload_file(self):
        print("Uploading file...")


print("=== OpenAI Client Demo ===")
client = OpenAIClient()
client.api_key = "sk-demo-key"
client.model = "gpt-4o"
client.temperature = 0.5

client.generate()
client.embed()
client.upload_file()


# ===========================================================
# EXAMPLE 2: Kubernetes Pod
# ===========================================================

class Pod:

    def __init__(self):
        self.name = ""
        self.namespace = ""
        self.status = ""
        self.node = ""
        self.image = ""

    def delete(self):
        print(f"Deleting pod: {self.name} from namespace: {self.namespace}")

    def restart(self):
        print(f"Restarting pod: {self.name}")

    def describe(self):
        print(f"Pod: {self.name} | Status: {self.status} | Node: {self.node}")

    def logs(self):
        print(f"Fetching logs for pod: {self.name}")


print("\n=== Kubernetes Pod Demo ===")
api_pod = Pod()
api_pod.name = "api-server-7d8f9"
api_pod.namespace = "default"
api_pod.status = "Running"
api_pod.node = "node-1"
api_pod.image = "myorg/api-server:latest"

api_pod.describe()
api_pod.logs()
api_pod.restart()

# -------------------------------------------------------
# Create a second pod object — show independence again
# -------------------------------------------------------

worker_pod = Pod()
worker_pod.name = "worker-queue-5x2k1"
worker_pod.namespace = "background-jobs"
worker_pod.status = "CrashLoopBackOff"
worker_pod.node = "node-3"

print()
worker_pod.describe()
worker_pod.delete()

# -------------------------------------------------------
# TEACH:
# Two completely different domains — GenAI and Kubernetes —
# but the EXACT SAME pattern:
#   Attributes (data) + Methods (actions) = Object
# This is the shape of OOP everywhere.
# -------------------------------------------------------
