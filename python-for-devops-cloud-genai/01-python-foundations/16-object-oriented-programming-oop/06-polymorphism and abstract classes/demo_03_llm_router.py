# demo_03_llm_router.py
# ============================================================
# VIDEO DEMO — Parts 5 & 6
# THE CENTERPIECE DEMO OF THIS VIDEO
# Show: Real LLM router, then add Gemini without touching the loop
# ============================================================

class LLM:
    def generate(self, prompt):
        pass

    def embed(self, text):
        pass

    def list_models(self):
        pass


class OpenAI(LLM):

    def generate(self, prompt):
        # In real code: calls OpenAI's REST API
        return f"[OpenAI GPT-4o] {prompt} → Here is GPT's response."

    def embed(self, text):
        return f"[OpenAI text-embedding-3-small] Embedding: '{text}'"

    def list_models(self):
        return ["gpt-4o", "gpt-4o-mini", "text-embedding-3-small"]


class Claude(LLM):

    def generate(self, prompt):
        # In real code: calls Anthropic's API
        return f"[Claude 3.5 Sonnet] {prompt} → Here is Claude's response."

    def embed(self, text):
        return f"[Claude Embed] Embedding: '{text}'"

    def list_models(self):
        return ["claude-3-5-sonnet", "claude-3-haiku"]


class Ollama(LLM):

    def generate(self, prompt):
        # In real code: calls localhost:11434
        return f"[Ollama llama3] {prompt} → Here is the local model's response."

    def embed(self, text):
        return f"[Ollama Embed] Embedding: '{text}'"

    def list_models(self):
        return ["llama3", "mistral", "codellama"]


# -------------------------------------------------------
# THE ROUTER — this never changes, no matter how many
# providers are added
# -------------------------------------------------------

def run_router(models, prompt):
    print(f"\nPrompt: {prompt}")
    print("-" * 60)
    for model in models:
        response = model.generate(prompt)
        print(response)


# -------------------------------------------------------
# STEP 1: Start with three providers
# -------------------------------------------------------

models = [OpenAI(), Claude(), Ollama()]

run_router(models, "Explain Kubernetes in one line")
run_router(models, "What is a Docker container?")


# -------------------------------------------------------
# STEP 2: Add Gemini — PAUSE HERE on screen
# Point at the run_router function and say:
# "This function will NOT change. Watch."
# -------------------------------------------------------

print("\n\n=== Adding Gemini — router does NOT change ===\n")


class Gemini(LLM):

    def generate(self, prompt):
        return f"[Google Gemini 1.5] {prompt} → Here is Gemini's response."

    def embed(self, text):
        return f"[Gemini Embed] Embedding: '{text}'"

    def list_models(self):
        return ["gemini-1.5-pro", "gemini-1.5-flash"]


models.append(Gemini())   # one line — that's all

run_router(models, "Explain Kubernetes in one line")

# -------------------------------------------------------
# TEACH (this is the pause moment):
# "The router function — run_router — did not change."
# "The loop inside it — did not change."
# "We added one class. Plugged it into the list. Done."
# "This is the Open-Closed Principle in action."
# "Open for extension (new providers). Closed for modification (existing loop)."
# -------------------------------------------------------


# -------------------------------------------------------
# STEP 3: List all models from all providers
# -------------------------------------------------------

print("\n=== Available models across all providers ===")
for model in models:
    provider_name = type(model).__name__
    available = model.list_models()
    print(f"{provider_name}: {available}")
