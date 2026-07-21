"""
DEMO 3: DevOps Use Case - Turning a Raw Cloud Error Log Into a Plain-English Summary

Use case: A cloud monitoring tool just dumped a wall of error text into
your terminal at 2 AM. Instead of manually parsing it, hand it to the
OpenAI API and get a one-paragraph summary a non-technical teammate
could also understand, plus a likely root cause category.

Requires the same .env setup as demo 1.

Run this file directly:  python 03_devops_log_summarizer.py
"""

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


# A realistic-looking (but fabricated) raw error log, exactly the kind of
# thing a cloud provider's monitoring dashboard might dump on you.
raw_cloud_log = """
2024-03-15T02:14:07Z ERROR [order-service] Connection to database timed out after 5000ms
2024-03-15T02:14:07Z WARN  [order-service] Retrying connection, attempt 1 of 3
2024-03-15T02:14:12Z ERROR [order-service] Connection to database timed out after 5000ms
2024-03-15T02:14:12Z WARN  [order-service] Retrying connection, attempt 2 of 3
2024-03-15T02:14:17Z ERROR [order-service] Connection to database timed out after 5000ms
2024-03-15T02:14:17Z ERROR [order-service] Max retries exceeded, circuit breaker opened
2024-03-15T02:14:18Z ERROR [load-balancer] Health check failed for order-service, marking unhealthy
2024-03-15T02:14:18Z INFO  [load-balancer] Routing traffic away from unhealthy instance i-0a1b2c3d
"""

SYSTEM_INSTRUCTIONS = (
    "You are a Site Reliability Engineer assistant. You explain raw cloud "
    "error logs in plain English for a non-technical teammate, in three "
    "short parts: what happened, likely root cause category, and one "
    "sensible next step. Keep the whole answer under 100 words."
)

response = client.responses.create(
    model="gpt-5-mini",
    instructions=SYSTEM_INSTRUCTIONS,
    input=f"Here is the raw log:\n\n{raw_cloud_log}",
)

print("Plain-English incident summary:")
print(response.output_text)


# ---------------------------------------------------------------------------
# Why this matters for DevOps/Cloud work:
# - A junior engineer or an on-call teammate from another team can read
#   this summary instantly, instead of parsing timestamps and stack traces.
# - The same pattern scales to summarizing Kubernetes pod events, CI/CD
#   pipeline failures, or cloud billing anomaly reports - anywhere raw,
#   technical text needs to become a quick, readable explanation.
# ---------------------------------------------------------------------------
