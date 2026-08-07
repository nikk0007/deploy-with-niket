"""
Pydantic Custom Validation - field_validator on a Single Field
Real world use case: Gym Membership ID must follow a fixed format
"""

from pydantic import BaseModel, field_validator


class GymMember(BaseModel):
    member_id: str
    name: str

    @field_validator("member_id")
    @classmethod
    def validate_member_id(cls, v: str) -> str:
        if not v.startswith("GM-"):
            raise ValueError("member_id must start with 'GM-', e.g. GM-10432")
        if not v[3:].isdigit():
            raise ValueError("member_id must end with digits after 'GM-'")
        return v


# Valid case
member = GymMember(member_id="GM-10432", name="Rahul Sharma")
print(member)

# Invalid case - uncomment to see validation error
# GymMember(member_id="10432", name="Rahul Sharma")
