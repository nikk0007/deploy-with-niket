# demo_02_polymorphism_and_overriding.py
# ============================================================
# VIDEO DEMO — Parts 3, 4 & 5
# Show: Method overriding + the polymorphic loop
# This is the core "aha" demo of the video
# ============================================================

class LLM:
    """Parent class — defines the common interface."""

    def generate(self, prompt):
        pass   # children override this with their own implementation

    def embed(self, text):
        pass   # children override this too


# -------------------------------------------------------
# Each child OVERRIDES the parent's methods
# -------------------------------------------------------

class OpenAI(LLM):

    def generate(self, prompt):
        return f"[OpenAI GPT]  → {prompt}"

    def embed(self, text):
        return f"[OpenAI Embed] → {text}"


class Claude(LLM):

    def generate(self, prompt):
        return f"[Anthropic Claude] → {prompt}"

    def embed(self, text):
        return f"[Claude Embed] → {text}"


class Ollama(LLM):

    def generate(self, prompt):
        return f"[Ollama Local Model] → {prompt}"

    def embed(self, text):
        return f"[Ollama Embed] → {text}"


# -------------------------------------------------------
# STEP 1: The polymorphic loop — zero if-elif
# -------------------------------------------------------

models = [OpenAI(), Claude(), Ollama()]
prompt = "Explain Kubernetes in one line"

print("=== Polymorphic generate() — one loop, all providers ===")
for model in models:
    result = model.generate(prompt)
    print(result)


# -------------------------------------------------------
# STEP 2: Add embed — same loop, same principle
# -------------------------------------------------------

print("\n=== Polymorphic embed() — same loop pattern ===")
for model in models:
    result = model.embed("container orchestration")
    print(result)


# -------------------------------------------------------
# PAUSE AND ASK:
# "How many if-elif blocks do you see here?"
# "Zero."
# "How many times do we rewrite the loop for a new method?"
# "Never — the loop is the same for generate and embed."
# -------------------------------------------------------


# -------------------------------------------------------
# STEP 3: Python's method lookup — show it explicitly
# -------------------------------------------------------

print("\n=== Method lookup: child wins over parent ===")

# Create one of each type
o = OpenAI()
c = Claude()
ol = Ollama()

# All three call generate() — each gets its OWN version
print(f"type: {type(o).__name__} → {o.generate('prompt')}")
print(f"type: {type(c).__name__} → {c.generate('prompt')}")
print(f"type: {type(ol).__name__} → {ol.generate('prompt')}")
