# =========================================================
# FastAPI Series - Episode 1 Demo
# "Cloud Ops Health Dashboard API"
#
# This is the same style of demo shown in the reference course
# (index route, a second route, and a JSON route), but rebuilt
# around a DevOps / Cloud Monitoring use case instead of a
# movie-listing use case.
#
# Run this with:
#   fastapi dev main.py
#
# Then visit:
#   http://127.0.0.1:8000/            -> welcome message
#   http://127.0.0.1:8000/status      -> plain text status
#   http://127.0.0.1:8000/servers     -> JSON list of servers
#   http://127.0.0.1:8000/docs        -> auto-generated interactive docs
# =========================================================

from fastapi import FastAPI

# Create the FastAPI app instance.
# This "app" object is what we use to register every API route.
app = FastAPI(
    title="Cloud Ops Health Dashboard API",
    description="A simple demo API for FastAPI Series Episode 1",
)


@app.get("/")
def index():
    """
    Root route.
    Triggered when someone visits: http://127.0.0.1:8000/
    """
    return "Welcome to the Cloud Ops Health Dashboard API"


@app.get("/status")
def status():
    """
    A simple text status route.
    Triggered when someone visits: http://127.0.0.1:8000/status
    """
    return "All systems operational"


@app.get("/servers")
def get_servers():
    """
    Returns a JSON response listing the status of a few
    (fake/demo) servers across different cloud providers.
    Triggered when someone visits: http://127.0.0.1:8000/servers
    """
    servers = {
        "server_1": "web-app-prod (AWS EC2) - Running",
        "server_2": "ai-inference-node (GCP Compute) - Running",
        "server_3": "ci-cd-runner (Azure VM) - Degraded",
    }
    return servers
