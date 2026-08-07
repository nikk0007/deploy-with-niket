"""
Pydantic Custom Validation - field_validator with mode='before'
Real world use case: A cab booking API sends distance as a string
like "12 km", but we want to store it internally as a clean float
"""

from pydantic import BaseModel, field_validator


class CabRide(BaseModel):
    ride_id: str
    distance_km: float

    @field_validator("distance_km", mode="before")
    @classmethod
    def parse_distance(cls, v):
        # mode="before" runs BEFORE Pydantic tries to coerce the value
        # into a float, so we can clean up raw/messy input first
        if isinstance(v, str):
            cleaned = v.lower().replace("km", "").strip()
            return float(cleaned)
        return v


ride = CabRide(ride_id="RIDE-9081", distance_km="12 km")
print(ride)
print(type(ride.distance_km))

# Also works if the caller already sends a clean float
ride_2 = CabRide(ride_id="RIDE-9082", distance_km=8.5)
print(ride_2)
