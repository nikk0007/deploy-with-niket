# demo_05_realworld_patterns.py
# ============================================================
# VIDEO DEMO — Part 9 (Real SDK Examples)
# Show: Same polymorphism pattern in two more real scenarios:
# 1. Notification service (Slack, Email, Teams, Discord)
# 2. Cloud provider abstraction (AWS, Azure, GCP)
# ============================================================

from abc import ABC, abstractmethod


# ===========================================================
# EXAMPLE 1: Notification Service
# DevOps alert routing — Slack, Email, Teams, Discord
# ===========================================================

class Notifier(ABC):

    @abstractmethod
    def send(self, message: str, channel: str) -> str:
        pass

    @abstractmethod
    def is_available(self) -> bool:
        pass


class SlackNotifier(Notifier):

    def send(self, message, channel):
        return f"[Slack #{channel}] {message}"

    def is_available(self):
        return True   # in real code: check Slack API health


class EmailNotifier(Notifier):

    def send(self, message, channel):
        return f"[Email → {channel}] {message}"

    def is_available(self):
        return True


class TeamsNotifier(Notifier):

    def send(self, message, channel):
        return f"[Microsoft Teams → {channel}] {message}"

    def is_available(self):
        return True


class DiscordNotifier(Notifier):

    def send(self, message, channel):
        return f"[Discord #{channel}] {message}"

    def is_available(self):
        return False   # simulate: Discord integration is down


print("=== Notification Router ===")

active_notifiers = [
    SlackNotifier(),
    EmailNotifier(),
    TeamsNotifier(),
    DiscordNotifier(),
]

alert = "ALERT: Kubernetes pod crashloopbackoff in production namespace"

for notifier in active_notifiers:
    if notifier.is_available():
        result = notifier.send(alert, "devops-alerts")
        print(result)
    else:
        print(f"[{type(notifier).__name__}] Skipped — not available")

# -------------------------------------------------------
# TEACH:
# One loop. Four notifiers. No if-elif.
# To add Discord tomorrow when it comes back online —
# just flip is_available() to True. The loop stays the same.
# -------------------------------------------------------


# ===========================================================
# EXAMPLE 2: Cloud Provider Abstraction
# ===========================================================

class CloudProvider(ABC):

    def __init__(self, region):
        self.region = region

    @abstractmethod
    def create_vm(self, name: str, instance_type: str) -> str:
        pass

    @abstractmethod
    def delete_vm(self, vm_id: str) -> str:
        pass

    @abstractmethod
    def list_vms(self) -> list:
        pass


class AWS(CloudProvider):

    def create_vm(self, name, instance_type):
        return f"[AWS EC2] Created '{name}' ({instance_type}) in {self.region}"

    def delete_vm(self, vm_id):
        return f"[AWS EC2] Terminated instance {vm_id} in {self.region}"

    def list_vms(self):
        return ["i-0abc123", "i-0def456"]


class Azure(CloudProvider):

    def create_vm(self, name, instance_type):
        return f"[Azure VM] Created '{name}' ({instance_type}) in {self.region}"

    def delete_vm(self, vm_id):
        return f"[Azure VM] Deleted VM {vm_id} in {self.region}"

    def list_vms(self):
        return ["vm-prod-001", "vm-staging-002"]


class GCP(CloudProvider):

    def create_vm(self, name, instance_type):
        return f"[GCP Compute] Created '{name}' ({instance_type}) in {self.region}"

    def delete_vm(self, vm_id):
        return f"[GCP Compute] Deleted instance {vm_id} in {self.region}"

    def list_vms(self):
        return ["instance-1", "instance-2"]


print("\n=== Cloud Provider Abstraction ===")

providers = [
    AWS("ap-south-1"),
    Azure("eastus"),
    GCP("asia-south1"),
]

# Same operations across all providers — zero conditionals
for provider in providers:
    print(provider.create_vm("web-server", "medium"))

print()
for provider in providers:
    vms = provider.list_vms()
    print(f"{type(provider).__name__}: {vms}")

# -------------------------------------------------------
# TEACH:
# create_vm(), delete_vm(), list_vms() — same interface.
# AWS, Azure, GCP — different implementations.
# Infrastructure automation code stays the same
# even when you add a new cloud provider.
# -------------------------------------------------------
