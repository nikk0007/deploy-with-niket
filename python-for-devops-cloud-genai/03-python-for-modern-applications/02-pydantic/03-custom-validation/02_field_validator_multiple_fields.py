"""
Pydantic Custom Validation - field_validator Applied to Multiple Fields
Real world use case: Event registration where both event_code and
ticket_code must follow the same uppercase-alphanumeric rule
"""

from pydantic import BaseModel, field_validator


class EventRegistration(BaseModel):
    event_code: str
    ticket_code: str
    attendee_name: str

    @field_validator("event_code", "ticket_code")
    @classmethod
    def codes_must_be_uppercase_alphanumeric(cls, v: str) -> str:
        if not v.isalnum():
            raise ValueError("Code must contain only letters and digits")
        if not v.isupper():
            raise ValueError("Code must be uppercase, e.g. EVT2024 or TCKT881")
        return v


registration = EventRegistration(
    event_code="DEVCONF01",
    ticket_code="TCKT8842",
    attendee_name="Neha Kapoor"
)

print(registration)

# Invalid case - uncomment to see validation error
# EventRegistration(event_code="devconf01", ticket_code="TCKT8842", attendee_name="Neha Kapoor")
