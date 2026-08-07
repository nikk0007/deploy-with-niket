"""
Pydantic Custom Validation - Real World Example: Platform Account Signup
Combines field_validator (email normalization, password strength)
with model_validator (confirm_password match)
"""

import re
from pydantic import BaseModel, field_validator, model_validator

PASSWORD_PATTERN = re.compile(r"^(?=.*[A-Z])(?=.*\d).{8,}$")


class PlatformSignup(BaseModel):
    email: str
    password: str
    confirm_password: str

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        if not PASSWORD_PATTERN.match(v):
            raise ValueError(
                "password must be at least 8 characters long and contain "
                "at least one uppercase letter and one digit"
            )
        return v

    @model_validator(mode="after")
    def validate_passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("password and confirm_password do not match")
        return self


signup = PlatformSignup(
    email="  DevOpsEngineer@TechNova.io  ",
    password="CloudOps2026",
    confirm_password="CloudOps2026"
)

print(signup)

# Invalid cases - uncomment to see validation errors
# PlatformSignup(email="user@technova.io", password="weakpass", confirm_password="weakpass")
# PlatformSignup(email="user@technova.io", password="CloudOps2026", confirm_password="CloudOps99")
