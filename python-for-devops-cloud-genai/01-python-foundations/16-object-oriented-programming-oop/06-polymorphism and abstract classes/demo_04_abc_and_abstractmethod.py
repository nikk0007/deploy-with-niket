# demo_04_abc_and_abstractmethod.py
# ============================================================
# VIDEO DEMO — Parts 7 & 8
# Show: What breaks WITHOUT ABC, then enforce with ABC
# ============================================================

from abc import ABC, abstractmethod


# -------------------------------------------------------
# STEP 1: THE PROBLEM — no rules, silent failure
# -------------------------------------------------------

print("=== STEP 1: Without ABC — silent failure ===\n")


class LLMNoRules:
    def generate(self, prompt):
        pass   # just pass — no enforcement

    def embed(self, text):
        pass


class DeepSeekIncomplete(LLMNoRules):
    pass   # developer forgot to implement generate()


# No error when creating the object
ds = DeepSeekIncomplete()
print("DeepSeekIncomplete object created — no error yet.")

# No error when calling generate() either
result = ds.generate("Explain CI/CD")
print(f"ds.generate() returned: {result}")   # None — silently wrong
print("Application continues. Bug may surface much later.\n")


# -------------------------------------------------------
# STEP 2: WITH ABC — enforcement at instantiation time
# -------------------------------------------------------

print("=== STEP 2: With ABC — error at the right moment ===\n")


class LLM(ABC):

    @abstractmethod
    def generate(self, prompt):
        pass

    @abstractmethod
    def embed(self, text):
        pass

    @abstractmethod
    def list_models(self):
        pass


# CHECK A: Can the abstract class itself be instantiated?
print("--- Check A: Instantiating the abstract LLM directly ---")
try:
    llm = LLM()
except TypeError as e:
    print(f"TypeError: {e}")
    print("Good — abstract classes cannot be used directly.\n")


# CHECK B: Incomplete child class
class DeepSeekMissing(LLM):
    pass   # all three abstractmethods are missing

print("--- Check B: Incomplete child (no methods implemented) ---")
try:
    ds2 = DeepSeekMissing()
except TypeError as e:
    print(f"TypeError: {e}")
    print("Python caught it immediately — at instantiation, not at runtime.\n")


# CHECK C: Partially implemented child
class DeepSeekPartial(LLM):
    def generate(self, prompt):
        return f"[DeepSeek] {prompt}"
    # embed() and list_models() still missing

print("--- Check C: Partial child (only generate implemented) ---")
try:
    ds3 = DeepSeekPartial()
except TypeError as e:
    print(f"TypeError: {e}")
    print("Still fails — ALL abstractmethods must be implemented.\n")


# CHECK D: Fully implemented child — this is what we want
class DeepSeekComplete(LLM):

    def generate(self, prompt):
        return f"[DeepSeek Chat] {prompt}"

    def embed(self, text):
        return f"[DeepSeek Embed] {text}"

    def list_models(self):
        return ["deepseek-chat", "deepseek-coder"]

print("--- Check D: Complete child (all methods implemented) ---")
ds4 = DeepSeekComplete()
print("Object created successfully.")
print(ds4.generate("Explain CI/CD pipelines"))
print(ds4.list_models())


# -------------------------------------------------------
# STEP 3: Full LLM ABC with all providers including DeepSeek
# -------------------------------------------------------

print("\n=== STEP 3: Full LLM router with ABC enforcement ===\n")


class OpenAI(LLM):
    def generate(self, prompt):
        return f"[OpenAI] {prompt}"

    def embed(self, text):
        return f"[OpenAI Embed] {text}"

    def list_models(self):
        return ["gpt-4o", "gpt-4o-mini"]


class Claude(LLM):
    def generate(self, prompt):
        return f"[Claude] {prompt}"

    def embed(self, text):
        return f"[Claude Embed] {text}"

    def list_models(self):
        return ["claude-3-5-sonnet", "claude-3-haiku"]


class Ollama(LLM):
    def generate(self, prompt):
        return f"[Ollama] {prompt}"

    def embed(self, text):
        return f"[Ollama Embed] {text}"

    def list_models(self):
        return ["llama3", "mistral"]


models = [OpenAI(), Claude(), Ollama(), DeepSeekComplete()]

for model in models:
    print(model.generate("Explain Docker networking"))

# -------------------------------------------------------
# TEACH:
# ABC does two things:
#   1. Prevents the abstract class from being used directly
#   2. Forces every child to implement every @abstractmethod
#      — at instantiation time, not runtime
# The error appears the moment someone tries to create
# an incomplete object — not two weeks later in production.
# -------------------------------------------------------
