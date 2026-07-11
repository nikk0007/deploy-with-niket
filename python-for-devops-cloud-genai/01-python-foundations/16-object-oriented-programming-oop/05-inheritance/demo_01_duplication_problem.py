# demo_01_duplication_problem.py
# ============================================================
# VIDEO DEMO — Part 1
# Show: The copy-paste problem across multiple LLM classes.
# Run this BEFORE introducing inheritance — make students FEEL the pain.
# ============================================================

# -------------------------------------------------------
# STEP 1: Four providers, same methods repeated everywhere
# -------------------------------------------------------

class OpenAI:
    def generate(self):
        print("Generating with OpenAI...")

    def embed(self):
        print("Embedding with OpenAI...")

    def list_models(self):
        print("Listing OpenAI models...")         # same logic in all four


class Claude:
    def generate(self):
        print("Generating with Claude...")

    def embed(self):
        print("Embedding with Claude...")

    def list_models(self):
        print("Listing Claude models...")         # same logic duplicated


class Gemini:
    def generate(self):
        print("Generating with Gemini...")

    def embed(self):
        print("Embedding with Gemini...")

    def list_models(self):
        print("Listing Gemini models...")         # duplicated again


class Ollama:
    def generate(self):
        print("Generating with Ollama...")

    def embed(self):
        print("Embedding with Ollama...")

    def list_models(self):
        print("Listing Ollama models...")         # duplicated a fourth time


# -------------------------------------------------------
# STEP 2: Use them — they work, but notice the design smell
# -------------------------------------------------------

providers = [OpenAI(), Claude(), Gemini(), Ollama()]

for provider in providers:
    provider.list_models()

# -------------------------------------------------------
# PAUSE AND ASK STUDENTS:
# "If list_models() needs a new log line added — where do you add it?"
# "If get_pricing() needs to be added to all four — how many places?"
# "If one developer forgets to update Ollama — what happens in production?"
#
# This is the problem. The next demo shows the solution.
# -------------------------------------------------------
