"""
Pydantic Nested Models - Real World Use Case: AWS Infra Config
Models a simplified AWS VPC setup with nested Subnets and Security Group rules
"""

from pydantic import BaseModel
from typing import List, Dict


class SecurityGroupRule(BaseModel):
    protocol: str
    port: int
    source: str


class Subnet(BaseModel):
    cidr_block: str
    availability_zone: str
    is_public: bool


class VPCConfig(BaseModel):
    vpc_id: str
    cidr_block: str
    subnets: List[Subnet]
    security_group_rules: List[SecurityGroupRule]


class InfraConfig(BaseModel):
    project_name: str
    region: str
    vpc: VPCConfig
    tags: Dict[str, str] = {}


infra_data = {
    "project_name": "technova-platform",
    "region": "ap-south-1",
    "vpc": {
        "vpc_id": "vpc-0abc123",
        "cidr_block": "10.0.0.0/16",
        "subnets": [
            {"cidr_block": "10.0.1.0/24", "availability_zone": "ap-south-1a", "is_public": True},
            {"cidr_block": "10.0.2.0/24", "availability_zone": "ap-south-1b", "is_public": False}
        ],
        "security_group_rules": [
            {"protocol": "tcp", "port": 443, "source": "0.0.0.0/0"},
            {"protocol": "tcp", "port": 22, "source": "10.0.0.0/16"}
        ]
    },
    "tags": {"environment": "production", "owner": "platform-team"}
}

infra = InfraConfig(**infra_data)
print(infra)
public_subnets = [s.cidr_block for s in infra.vpc.subnets if s.is_public]
print("Public subnets:", public_subnets)
