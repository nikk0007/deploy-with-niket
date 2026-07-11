# demo_01_if_elif_problem.py
# ============================================================
# VIDEO DEMO — Part 2
# Show: The if-elif hell before polymorphism.
# Run this FIRST — make students feel the pain of this design.
# ============================================================

class OpenAI:
    def generate(self, prompt):
        return f"[OpenAI] {prompt}"

    def embed(self, text):
        return f"[OpenAI Embed] {text}"

class Claude:
    def generate(self, prompt):
        return f"[Claude] {prompt}"

    def embed(self, text):
        return f"[Claude Embed] {text}"

class Ollama:
    def generate(self, prompt):
        return f"[Ollama] {prompt}"

    def embed(self, text):
        return f"[Ollama Embed] {text}"


openai = OpenAI()
claude = Claude()
ollama = Ollama()

# -------------------------------------------------------
# Simulate user selecting a provider at runtime
# -------------------------------------------------------

selected_providers = ["openai", "claude", "ollama"]
prompt = "Explain Kubernetes in one line"

print("=== PROBLEM: if-elif for generate() ===")

for provider in selected_providers:
    if provider == "openai":
        result = openai.generate(prompt)
    elif provider == "claude":
        result = claude.generate(prompt)
    elif provider == "ollama":
        result = ollama.generate(prompt)
    print(result)

print()
print("=== PROBLEM: Same if-elif needed again for embed() ===")

text = "container orchestration"

for provider in selected_providers:
    if provider == "openai":
        result = openai.embed(text)
    elif provider == "claude":
        result = claude.embed(text)
    elif provider == "ollama":
        result = ollama.embed(text)
    print(result)

# -------------------------------------------------------
# PAUSE AND ASK:
# "We added a second feature (embed) and had to rewrite
#  the entire if-elif block again."
# "Now imagine adding image_generation(), list_models(),
#  and a fourth provider Gemini — across 12 files."
# "What if one developer forgets to update 3 of the 12 files?"
#
# This is the problem. Next demo shows the fix.
# -------------------------------------------------------
