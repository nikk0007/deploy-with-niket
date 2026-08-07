# demo_04_genai_and_devops_models.py
# ============================================================
# VIDEO DEMO — Parts 9 (GenAI Demo)
# Show: Real-world Pydantic models for GenAI and DevOps use cases
# These are the kinds of models students will actually write at work
# ============================================================

from pydantic import BaseModel, ValidationError


# ===========================================================
# EXAMPLE 1: LLM Agent Configuration (GenAI)
# This is the kind of config LangChain/CrewAI agents use
# ===========================================================

class LLMAgentConfig(BaseModel):
    model_name: str
    system_prompt: str
    temperature: float = 0.7      # optional, default 0.7
    max_tokens: int = 1024        # optional, default 1024
    streaming: bool = False       # optional, default False


print("=== LLM Agent Config ===\n")

# Valid config — all fields provided
agent = LLMAgentConfig(
    model_name="claude-3-5-sonnet",
    system_prompt="You are a cloud infrastructure expert who explains concepts clearly.",
    temperature=0.5,
    max_tokens=2048,
    streaming=True
)

print("Valid agent config:")
print(agent)
print(f"\nmodel_name  : {agent.model_name}")
print(f"temperature : {agent.temperature}")
print(f"streaming   : {agent.streaming}")

# Config from a dict (simulating reading from a JSON file)
print("\nCreating from config dict:")
config_dict = {
    "model_name": "gpt-4o",
    "system_prompt": "You are a DevOps expert.",
    "temperature": "0.3",    # string — Pydantic will coerce to float
}
agent2 = LLMAgentConfig(**config_dict)
print(agent2)
print(f"temperature type: {type(agent2.temperature)}")   # float — coerced!

# Invalid config — temperature as text
print("\nInvalid config (temperature = 'warm'):")
try:
    LLMAgentConfig(
        model_name="gpt-4o",
        system_prompt="You are a DevOps expert.",
        temperature="warm"   # ❌ cannot convert
    )
except ValidationError as e:
    print(e)


# ===========================================================
# EXAMPLE 2: Kubernetes Deployment Config (DevOps)
# ===========================================================

class K8sDeploymentConfig(BaseModel):
    service_name: str
    image: str
    replicas: int
    namespace: str = "default"    # optional, default "default"
    rolling_update: bool = True   # optional, default True
    memory_limit: str = "512Mi"   # optional, default "512Mi"


print("\n\n=== Kubernetes Deployment Config ===\n")

deploy = K8sDeploymentConfig(
    service_name="payments-api",
    image="myorg/payments-api:v2.3.1",
    replicas=3,
    namespace="production",
    rolling_update=True,
    memory_limit="1Gi"
)

print("Valid K8s deployment config:")
print(deploy)

# Minimal config — only required fields
print("\nMinimal config (only required fields):")
minimal = K8sDeploymentConfig(
    service_name="batch-worker",
    image="myorg/batch-worker:latest",
    replicas=2
)
print(minimal)

# Show defaults applied
print(f"\nDefaults applied:")
print(f"  namespace      : {minimal.namespace}")
print(f"  rolling_update : {minimal.rolling_update}")
print(f"  memory_limit   : {minimal.memory_limit}")

# Invalid — replicas as string that can't convert
print("\nInvalid (replicas = 'many'):")
try:
    K8sDeploymentConfig(
        service_name="api",
        image="myorg/api:latest",
        replicas="many"   # ❌
    )
except ValidationError as e:
    print(e)


# ===========================================================
# EXAMPLE 3: CI/CD Pipeline Config (DevOps)
# ===========================================================

class PipelineConfig(BaseModel):
    pipeline_name: str
    repo_url: str
    branch: str = "main"
    run_tests: bool = True
    deploy_on_success: bool = False
    timeout_minutes: int = 30


print("\n\n=== CI/CD Pipeline Config ===\n")

# Simulate loading from a YAML/JSON config file
raw_config = {
    "pipeline_name": "deploy-infra",
    "repo_url": "git@github.com:myorg/infra-automation.git",
    "branch": "release/v3",
    "run_tests": "true",           # string — Pydantic coerces to True
    "deploy_on_success": 1,        # int 1 — Pydantic coerces to True
    "timeout_minutes": "45"        # string — Pydantic coerces to 45
}

pipeline = PipelineConfig(**raw_config)
print("Pipeline config (loaded from string-heavy config file):")
print(pipeline)

print(f"\nCoercion results:")
print(f"  run_tests type         : {type(pipeline.run_tests)} = {pipeline.run_tests}")
print(f"  deploy_on_success type : {type(pipeline.deploy_on_success)} = {pipeline.deploy_on_success}")
print(f"  timeout_minutes type   : {type(pipeline.timeout_minutes)} = {pipeline.timeout_minutes}")

# -------------------------------------------------------
# FINAL SUMMARY PRINTOUT
# -------------------------------------------------------

print("\n\n=== What We Demonstrated ===\n")
print("1. LLMAgentConfig   — AI agent config with optional fields and defaults")
print("2. K8sDeploymentConfig — Kubernetes config with namespace/memory defaults")
print("3. PipelineConfig   — CI/CD config where string values were coerced to correct types")
print()
print("In all three cases:")
print("  ✅ Valid data — object created, fields accessible")
print("  ✅ Coercible data — Pydantic converted string numbers/bools automatically")
print("  ❌ Invalid data — ValidationError raised immediately with clear message")
print()
print("This is exactly what Pydantic does in FastAPI, LangChain, and CrewAI.")
