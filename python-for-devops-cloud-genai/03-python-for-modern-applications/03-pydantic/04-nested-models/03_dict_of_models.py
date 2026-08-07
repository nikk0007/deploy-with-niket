"""
Pydantic Nested Models - Dictionary of Models
Real world use case: A Company with multiple Departments,
keyed by department code
"""

from pydantic import BaseModel
from typing import Dict


class Department(BaseModel):
    head: str
    employee_count: int
    budget_in_lakhs: float


class Company(BaseModel):
    name: str
    departments: Dict[str, Department]


company = Company(
    name="TechNova Solutions",
    departments={
        "engineering": {
            "head": "Aditya Kulkarni",
            "employee_count": 42,
            "budget_in_lakhs": 120.5
        },
        "devops": {
            "head": "Sneha Reddy",
            "employee_count": 8,
            "budget_in_lakhs": 35.0
        }
    }
)

print(company)
print("DevOps head:", company.departments["devops"].head)

for code, dept in company.departments.items():
    print(f"{code} -> head: {dept.head}, team size: {dept.employee_count}")
