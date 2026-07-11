# demo_06_common_mistakes.py
# ============================================================
# VIDEO DEMO — Common Mistakes Section
# Show: All three mistakes live, with clear explanations
# ============================================================


# ===========================================================
# MISTAKE 1: Forgetting super().__init__()
# ===========================================================

print("=== Mistake 1: Forgetting super().__init__() ===")


class LLM:
    def __init__(self, api_key):
        self.api_key = api_key

    def list_models(self):
        print("Listing models...")


class OpenAIForgotSuper(LLM):
    def __init__(self, api_key, model):
        self.model = model
        # MISTAKE: super().__init__(api_key) is missing


obj = OpenAIForgotSuper("sk-key", "gpt-4o")
print("model:", obj.model)     # works — child set this

try:
    print("api_key:", obj.api_key)
except AttributeError as e:
    print("AttributeError:", e)
    print("FIX: Add super().__init__(api_key) as the first line in the child's __init__\n")


# ===========================================================
# MISTAKE 2: Using inheritance for a "has-a" relationship
# ===========================================================

print("=== Mistake 2: Wrong use of inheritance (not is-a) ===")

# ❌ WRONG: EC2 inheriting from S3 makes no conceptual sense
# An EC2 instance is NOT an S3 bucket.
# Don't run this — just show it as a code example

wrong_code = """
class S3:
    def upload(self): ...
    def download(self): ...

class EC2(S3):          # ❌ EC2 is NOT an S3
    def start(self): ...
    def stop(self): ...
"""
print("WRONG inheritance (never do this):")
print(wrong_code)

# ✅ CORRECT: is-a relationships that make sense
correct_code = """
class LLM:
    def generate(self): ...

class OpenAI(LLM): ...     # ✅ OpenAI IS AN LLM
class Claude(LLM): ...     # ✅ Claude IS AN LLM

class CloudProvider:
    def authenticate(self): ...

class AWS(CloudProvider): ...  # ✅ AWS IS A CloudProvider
class GCP(CloudProvider): ...  # ✅ GCP IS A CloudProvider
"""
print("CORRECT inheritance (is-a test passes):")
print(correct_code)

print("IS-A Test:")
print("  OpenAI IS AN LLM        → ✅ use inheritance")
print("  Claude IS AN LLM        → ✅ use inheritance")
print("  EC2 IS AN S3            → ❌ wrong tool — use composition")
print("  EC2 HAS A network card  → use composition, not inheritance\n")


# ===========================================================
# MISTAKE 3: Inheritance hierarchy too deep
# ===========================================================

print("=== Mistake 3: Too many levels of inheritance ===")


# ❌ WRONG — unnecessary depth

class LLMBase:
    def generate(self): pass

class CloudLLM(LLMBase):        # level 2 — why does this exist?
    def generate(self): pass

class OpenAIBase(CloudLLM):     # level 3 — already getting weird
    def generate(self): pass

class EnterpriseOpenAI(OpenAIBase):      # level 4 — painful to follow
    def generate(self): pass

class AzureEnterpriseOpenAI(EnterpriseOpenAI):  # level 5 — who owns this?
    def generate(self):
        print("Calling Azure OpenAI Enterprise API...")

# Creating this object means the code searches 5 levels on every method call
obj_deep = AzureEnterpriseOpenAI()
obj_deep.generate()

print("\nThe hierarchy to reach this class:")
print("  AzureEnterpriseOpenAI")
print("    → EnterpriseOpenAI")
print("    → OpenAIBase")
print("    → CloudLLM")
print("    → LLMBase")
print()
print("Two to three levels is almost always enough.")
print("Deep hierarchies make debugging, testing, and maintenance very painful.")
print()


# ===========================================================
# SUMMARY: Inheritance rules at a glance
# ===========================================================

print("=== Summary: Inheritance Rules ===")
print()
print("✅ Move what is COMMON to the parent class")
print("✅ Keep what is SPECIFIC in each child class")
print("✅ Use super().__init__() to run the parent's constructor")
print("✅ Apply the is-a test before using inheritance")
print("✅ Limit inheritance depth to two or three levels")
print()
print("❌ Do not forget super().__init__()")
print("❌ Do not use inheritance for has-a relationships")
print("❌ Do not create deep inheritance chains (5+ levels)")
