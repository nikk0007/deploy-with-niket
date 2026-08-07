"""
Pydantic Nested Models - Real World Use Case: Docker Compose Config
Models a simplified docker-compose.yml file using a dictionary of Service models
"""

from pydantic import BaseModel
from typing import Dict, List


class Service(BaseModel):
    image: str
    ports: List[str] = []
    environment: Dict[str, str] = {}
    depends_on: List[str] = []


class DockerCompose(BaseModel):
    version: str = "3.9"
    services: Dict[str, Service]


compose_data = {
    "services": {
        "web": {
            "image": "technova/web-frontend:stable",
            "ports": ["80:80"],
            "depends_on": ["api"]
        },
        "api": {
            "image": "technova/api-service:stable",
            "ports": ["8000:8000"],
            "environment": {"DB_HOST": "db", "DB_PORT": "5432"},
            "depends_on": ["db"]
        },
        "db": {
            "image": "postgres:16",
            "environment": {"POSTGRES_PASSWORD": "changeme"}
        }
    }
}

compose = DockerCompose(**compose_data)
print(compose)

for service_name, service in compose.services.items():
    print(f"Service: {service_name} -> Image: {service.image}")
