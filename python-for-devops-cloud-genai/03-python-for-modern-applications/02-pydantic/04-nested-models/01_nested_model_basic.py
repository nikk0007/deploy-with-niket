"""
Pydantic Nested Models - Basic Example
Real world use case: Bank Account with a nested Branch model
"""

from pydantic import BaseModel


class Branch(BaseModel):
    branch_name: str
    ifsc_code: str
    city: str


class BankAccount(BaseModel):
    account_number: str
    holder_name: str
    branch: Branch


# 1. Creating the nested model by passing an already-built model object
branch = Branch(
    branch_name="Connaught Place",
    ifsc_code="HDFC0001234",
    city="Delhi"
)

account = BankAccount(
    account_number="50100234567",
    holder_name="Ananya Sharma",
    branch=branch
)

print(account)

# 2. Creating the same nested model directly from a dictionary
# Pydantic automatically converts the inner dict into a Branch model
account_data = {
    "account_number": "50100999888",
    "holder_name": "Rohan Verma",
    "branch": {
        "branch_name": "Andheri East",
        "ifsc_code": "ICIC0005678",
        "city": "Mumbai"
    }
}

account_from_dict = BankAccount(**account_data)
print(account_from_dict)

# Pydantic validates BOTH the account AND the nested branch automatically
print("City from nested model:", account_from_dict.branch.city)
