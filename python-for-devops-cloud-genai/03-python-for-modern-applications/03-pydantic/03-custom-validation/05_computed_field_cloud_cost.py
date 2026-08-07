"""
Pydantic Custom Validation - computed_field
Real world use case: Estimating the running cost of a cloud
compute instance based on hourly rate and hours running
"""

from pydantic import BaseModel, computed_field, Field


class CloudInstance(BaseModel):
    instance_id: str
    instance_type: str
    hourly_rate_usd: float
    hours_running: float = Field(..., ge=0)

    @computed_field
    @property
    def estimated_cost_usd(self) -> float:
        return round(self.hourly_rate_usd * self.hours_running, 2)


instance = CloudInstance(
    instance_id="i-0af928cd",
    instance_type="t3.medium",
    hourly_rate_usd=0.0416,
    hours_running=730  # roughly a month
)

print(instance)
print("Estimated monthly cost (USD):", instance.estimated_cost_usd)

# computed_field values are automatically included in model_dump()
print(instance.model_dump())
