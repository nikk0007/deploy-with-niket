"""
Pydantic Nested Models - Real World Use Case: Kubernetes Deployment
Models a simplified version of a Kubernetes Deployment manifest
"""

from pydantic import BaseModel
from typing import List, Dict


class ResourceLimits(BaseModel):
    cpu: str
    memory: str


class Container(BaseModel):
    name: str
    image: str
    ports: List[int]
    resources: ResourceLimits


class PodSpec(BaseModel):
    containers: List[Container]
    restart_policy: str = "Always"


class Deployment(BaseModel):
    api_version: str = "apps/v1"
    kind: str = "Deployment"
    name: str
    replicas: int
    labels: Dict[str, str]
    pod_spec: PodSpec


deployment_data = {
    "name": "payments-service",
    "replicas": 3,
    "labels": {"app": "payments-service", "tier": "backend"},
    "pod_spec": {
        "containers": [
            {
                "name": "payments-service",
                "image": "technova/payments-service:stable",
                "ports": [8080],
                "resources": {"cpu": "500m", "memory": "512Mi"}
            }
        ]
    }
}

deployment = Deployment(**deployment_data)
print(deployment)
print(f"Deployment '{deployment.name}' will run {deployment.replicas} replicas")
print("Container image:", deployment.pod_spec.containers[0].image)
