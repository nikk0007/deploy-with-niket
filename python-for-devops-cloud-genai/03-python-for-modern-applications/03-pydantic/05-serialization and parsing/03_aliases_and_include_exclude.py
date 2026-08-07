"""
DEMO 3: Aliases + Include/Exclude fields
        (Cloud API responses, and hiding secrets from logs)

Use case 1 (Aliases): Cloud provider APIs almost always return JSON in
camelCase ("instanceId", "cpuLimit"), but Python convention is snake_case
("instance_id", "cpu_limit"). Aliases let your model speak both languages.

Use case 2 (Include/Exclude): An LLM API request carries a secret API key.
You want to log the request for debugging, WITHOUT ever writing that key
into your log files.

Run this file directly:  python 03_aliases_and_include_exclude.py
"""

from typing import Optional
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# PART 1: ALIASES
# ---------------------------------------------------------------------------
class CloudInstanceStatus(BaseModel):
    # Field(alias=...) maps a camelCase JSON key to a clean, Pythonic
    # snake_case attribute name on the model.
    instance_id: str = Field(alias="instanceId")
    cpu_limit_cores: float = Field(alias="cpuLimit")
    is_running: bool = Field(alias="isRunning")
    region: Optional[str] = Field(default=None, alias="region")


# Exactly what a cloud provider's API would send back - camelCase keys
raw_response_from_cloud_api = {
    "instanceId": "vm-platform-01",
    "cpuLimit": 2.5,
    "isRunning": True,
    "region": "ap-south-1",
}

status = CloudInstanceStatus.model_validate(raw_response_from_cloud_api)
print("Parsed using the alias (instanceId -> instance_id):")
print(status)
print("  -> access it the Pythonic way:", status.instance_id)

# When you need to send data back OUT in the same camelCase shape the
# cloud API expects, pass by_alias=True to either dump method.
print("\nDumped back out with by_alias=True (Python dict, camelCase keys):")
print(status.model_dump(by_alias=True))

print("\nDumped back out with by_alias=True (JSON string, camelCase keys):")
print(status.model_dump_json(by_alias=True))

# Note: once a field has an alias, the model expects that alias when
# constructing it directly - CloudInstanceStatus(instance_id="...") would
# fail. Populating by BOTH the field name and the alias at once needs a
# small model setting that's outside the scope of today's video.


# ---------------------------------------------------------------------------
# PART 2: INCLUDE / EXCLUDE FIELDS
# ---------------------------------------------------------------------------
class LLMApiRequestLog(BaseModel):
    request_id: str
    prompt: str
    model_name: str
    api_key: str            # sensitive - must never reach a log file
    internal_user_id: str   # internal only - not useful to an external partner


log_entry = LLMApiRequestLog(
    request_id="req-77213",
    prompt="Summarize this quarter's cloud spend by service.",
    model_name="claude-sonnet-5",
    api_key="sk-live-do-not-print-this-anywhere",
    internal_user_id="usr-4471",
)

# exclude=  -> drop specific fields from the output. Perfect for keeping
# secrets out of logs and telemetry.
print("\nSafe to write to a log file (api_key excluded):")
print(log_entry.model_dump(exclude={"api_key"}))

# include=  -> keep ONLY the specified fields. Useful for building a
# smaller, public-facing response from a bigger internal model.
print("\nSafe to send to an external partner (only request_id + model_name):")
print(log_entry.model_dump(include={"request_id", "model_name"}))

# Both work identically on model_dump_json()
print("\nSame exclude rule, but as a JSON string for a log pipeline:")
print(log_entry.model_dump_json(exclude={"api_key", "internal_user_id"}))
