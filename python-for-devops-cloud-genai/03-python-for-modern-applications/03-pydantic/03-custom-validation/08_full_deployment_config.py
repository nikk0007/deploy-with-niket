"""
Pydantic Custom Validation - Capstone Example: Deployment Config
Combines everything from this lecture in one model:
- field_validator (single field) -> region check
- field_validator (mode='before') -> cleaning replica count input
- field_validator (multiple fields) -> namespace and image tag rules
- model_validator (mode='after') -> cross-field budget check
- computed_field -> estimated monthly cost
"""

import re
from pydantic import BaseModel, field_validator, model_validator, computed_field, Field

AWS_REGION_PATTERN = re.compile(r"^[a-z]{2}-[a-z]+-\d$")
K8S_NAMESPACE_PATTERN = re.compile(r"^[a-z0-9]([-a-z0-9]*[a-z0-9])?$")


class DeploymentConfig(BaseModel):
    service_name: str
    region: str
    namespace: str
    image: str
    replicas: int = Field(..., ge=1)
    hourly_cost_per_replica: float
    monthly_budget_usd: float

    # single field validator
    @field_validator("region")
    @classmethod
    def validate_region(cls, v: str) -> str:
        if not AWS_REGION_PATTERN.match(v):
            raise ValueError(f"'{v}' is not a valid AWS region format")
        return v

    # mode='before' - clean up raw replica input like "3 pods"
    @field_validator("replicas", mode="before")
    @classmethod
    def parse_replicas(cls, v):
        if isinstance(v, str):
            digits = "".join(ch for ch in v if ch.isdigit())
            return int(digits)
        return v

    # multiple fields sharing one validator
    @field_validator("namespace", "image")
    @classmethod
    def validate_naming(cls, v: str, info) -> str:
        if info.field_name == "namespace" and not K8S_NAMESPACE_PATTERN.match(v):
            raise ValueError("namespace must be lowercase alphanumeric or '-'")
        if info.field_name == "image":
            if ":" not in v or v.split(":")[-1] == "latest":
                raise ValueError("image must be tagged and cannot use 'latest'")
        return v

    # computed field - depends on replicas and hourly cost
    @computed_field
    @property
    def estimated_monthly_cost_usd(self) -> float:
        hours_in_month = 730
        return round(self.replicas * self.hourly_cost_per_replica * hours_in_month, 2)

    # model validator - cross-field check using the computed value
    @model_validator(mode="after")
    def validate_within_budget(self):
        if self.estimated_monthly_cost_usd > self.monthly_budget_usd:
            raise ValueError(
                f"estimated cost ${self.estimated_monthly_cost_usd} exceeds "
                f"monthly budget of ${self.monthly_budget_usd}"
            )
        return self


config = DeploymentConfig(
    service_name="recommendation-engine",
    region="ap-south-1",
    namespace="ai-prod",
    image="technova/recommendation-engine:1.9.0",
    replicas="4 pods",  # will be cleaned by mode='before'
    hourly_cost_per_replica=0.05,
    monthly_budget_usd=200.0
)

print(config)
print("Estimated monthly cost:", config.estimated_monthly_cost_usd)
print(config.model_dump())

# Invalid case - uncomment to see the budget check fail
# DeploymentConfig(
#     service_name="recommendation-engine",
#     region="ap-south-1",
#     namespace="ai-prod",
#     image="technova/recommendation-engine:1.9.0",
#     replicas=10,
#     hourly_cost_per_replica=0.05,
#     monthly_budget_usd=50.0
# )
