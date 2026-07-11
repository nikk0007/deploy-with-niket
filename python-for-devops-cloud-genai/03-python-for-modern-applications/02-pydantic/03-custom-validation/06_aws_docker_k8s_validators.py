"""
Pydantic Custom Validation - Real World DevOps/Cloud Validators
Covers three common validation needs:
1. AWS Region format
2. Docker image tag format (and blocking 'latest' in production)
3. Kubernetes namespace naming rules (RFC 1123 label)
"""

import re
from pydantic import BaseModel, field_validator

AWS_REGION_PATTERN = re.compile(r"^[a-z]{2}-[a-z]+-\d$")
K8S_NAMESPACE_PATTERN = re.compile(r"^[a-z0-9]([-a-z0-9]*[a-z0-9])?$")


class AWSResourceConfig(BaseModel):
    resource_name: str
    region: str

    @field_validator("region")
    @classmethod
    def validate_aws_region(cls, v: str) -> str:
        if not AWS_REGION_PATTERN.match(v):
            raise ValueError(
                f"'{v}' is not a valid AWS region format, e.g. 'ap-south-1' or 'us-east-1'"
            )
        return v


class DockerServiceConfig(BaseModel):
    service_name: str
    image: str  # format: repo/name:tag

    @field_validator("image")
    @classmethod
    def validate_image_tag(cls, v: str) -> str:
        if ":" not in v:
            raise ValueError("image must include a tag, e.g. 'technova/api:1.4.2'")
        tag = v.split(":")[-1]
        if tag == "latest":
            raise ValueError(
                "using the 'latest' tag is not allowed for production deployments, "
                "pin to a specific version instead"
            )
        return v


class KubernetesNamespaceConfig(BaseModel):
    namespace: str

    @field_validator("namespace")
    @classmethod
    def validate_namespace(cls, v: str) -> str:
        if len(v) > 63:
            raise ValueError("namespace must be 63 characters or fewer")
        if not K8S_NAMESPACE_PATTERN.match(v):
            raise ValueError(
                "namespace must be lowercase alphanumeric or '-', "
                "and cannot start or end with '-', e.g. 'payments-prod'"
            )
        return v


# --- Demo usage ---

aws_config = AWSResourceConfig(resource_name="payments-db", region="ap-south-1")
print(aws_config)

docker_config = DockerServiceConfig(service_name="api-gateway", image="technova/api-gateway:2.3.1")
print(docker_config)

k8s_config = KubernetesNamespaceConfig(namespace="payments-prod")
print(k8s_config)

# Invalid cases - uncomment to see validation errors
# AWSResourceConfig(resource_name="payments-db", region="Mumbai")
# DockerServiceConfig(service_name="api-gateway", image="technova/api-gateway:latest")
# KubernetesNamespaceConfig(namespace="Payments_Prod")
