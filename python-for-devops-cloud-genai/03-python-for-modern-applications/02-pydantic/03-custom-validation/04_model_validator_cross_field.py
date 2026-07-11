"""
Pydantic Custom Validation - model_validator with mode='after'
Real world use case: A flight booking where departure_time must
always be earlier than arrival_time - this needs BOTH fields at once,
so a single field_validator cannot do this job
"""

from pydantic import BaseModel, model_validator
from datetime import datetime


class FlightBooking(BaseModel):
    flight_number: str
    departure_time: datetime
    arrival_time: datetime

    @model_validator(mode="after")
    def validate_flight_times(self):
        if self.departure_time >= self.arrival_time:
            raise ValueError("arrival_time must be after departure_time")
        return self


booking = FlightBooking(
    flight_number="AI-202",
    departure_time="2026-08-01T09:00:00",
    arrival_time="2026-08-01T11:30:00"
)

print(booking)

# Invalid case - uncomment to see validation error
# FlightBooking(
#     flight_number="AI-202",
#     departure_time="2026-08-01T11:30:00",
#     arrival_time="2026-08-01T09:00:00"
# )
