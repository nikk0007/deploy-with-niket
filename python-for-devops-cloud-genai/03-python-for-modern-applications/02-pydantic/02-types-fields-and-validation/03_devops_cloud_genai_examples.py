"""
DEMO 3: Bringing it all together - DevOps, Cloud & GenAI use cases

Everything you learned with train tickets and food orders applies directly
to the config objects and API payloads you deal with every day as an
engineer: cloud VM requests, Kubernetes-style deployment configs, and
LLM / GenAI API requests.

Run this file directly:  python 03_devops_cloud_genai_examples.py
"""

from typing import Optional
from pydantic import BaseModel, Field, ValidationError


# ---------------------------------------------------------------------------
# CLOUD: Validating a VM provisioning request before it hits your cloud API
# ---------------------------------------------------------------------------
class CloudVMRequest(BaseModel):
    instance_name: str = Field(..., min_length=3, max_length=32)

    # pattern ensures only approved instance sizes can be requested,
    # instead of trusting whatever string a caller sends
    instance_type: str = Field(
        ...,
        pattern=r"^(small|medium|large|xlarge)$",
        description="Approved instance sizes only",
    )

    disk_size_gb: int = Field(..., ge=8, le=16384, description="Disk size in GB")
    region: str = Field(default="ap-south-1", description="Defaults to Mumbai region")
    tags: Optional[dict] = None   # optional metadata, e.g. {"team": "platform"}


# ---------------------------------------------------------------------------
# DEVOPS: A Kubernetes-style deployment config
# ---------------------------------------------------------------------------
class DeploymentConfig(BaseModel):
    app_name: str = Field(..., min_length=2, max_length=40)

    # gt = strictly greater than zero, so 0 replicas is rejected outright
    replica_count: int = Field(..., gt=0, le=100, description="Number of pod replicas")

    cpu_limit_cores: float = Field(..., gt=0, le=32, description="CPU cores per pod")
    memory_limit_mb: int = Field(..., ge=64, le=131072, description="Memory per pod, in MB")

    # image_tag defaults to "latest" but that default is intentionally risky -
    # a good code review would flag this, which is a nice teaching moment
    image_tag: str = Field(default="latest", pattern=r"^[a-zA-Z0-9_.\-]+$")

    autoscaling_enabled: bool = False


# ---------------------------------------------------------------------------
# GENAI: Validating an LLM API request before it reaches the model
# ---------------------------------------------------------------------------
class LLMPromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=8000)

    model_name: str = Field(
        default="claude-sonnet-5",
        pattern=r"^[a-z0-9\-]+$",
        description="Which model to call",
    )

    # Temperature controls randomness - constraining it prevents callers
    # from accidentally sending temperature=15 and getting garbage output
    temperature: float = Field(default=1.0, ge=0.0, le=2.0)

    max_tokens: int = Field(default=1024, gt=0, le=4096)

    system_prompt: Optional[str] = Field(default=None, max_length=2000)


# ---------------------------------------------------------------------------
# Everyday values (as if coming from a JSON API body / form / CLI args -
# note several are plain strings, showing automatic type conversion again)
# ---------------------------------------------------------------------------
vm_request = CloudVMRequest(
    instance_name="platform-api-01",
    instance_type="medium",
    disk_size_gb="100",     # string -> converted to int automatically
    tags={"team": "platform", "env": "staging"},
)
print("Cloud VM request:", vm_request)

deployment = DeploymentConfig(
    app_name="payments-service",
    replica_count="3",          # string -> int
    cpu_limit_cores=1.5,
    memory_limit_mb=512,
    autoscaling_enabled="true", # string -> bool
)
print("\nDeployment config:", deployment)

llm_request = LLMPromptRequest(
    prompt="Summarize this quarter's cloud spend by service.",
    temperature="0.4",   # string -> float
)
print("\nLLM request:", llm_request)


# ---------------------------------------------------------------------------
# Now watch each of these get rejected for a realistic mistake
# ---------------------------------------------------------------------------
broken_cases = [
    ("unapproved instance_type", lambda: CloudVMRequest(
        instance_name="ml-training-box", instance_type="jumbo-mega-large", disk_size_gb=200)),
    ("zero replicas requested", lambda: DeploymentConfig(
        app_name="checkout-service", replica_count=0, cpu_limit_cores=1, memory_limit_mb=256)),
    ("temperature out of range", lambda: LLMPromptRequest(
        prompt="Explain retry with exponential backoff.", temperature=5.0)),
    ("empty prompt sent to the model", lambda: LLMPromptRequest(prompt="")),
]

print("\n--- Realistic DevOps/Cloud/GenAI mistakes, caught before they cause damage ---")
for label, builder in broken_cases:
    try:
        builder()
        print(f"[UNEXPECTED] {label}: this should have failed but didn't")
    except ValidationError as e:
        print(f"[BLOCKED] {label} -> {e.errors()[0]['msg']}")
