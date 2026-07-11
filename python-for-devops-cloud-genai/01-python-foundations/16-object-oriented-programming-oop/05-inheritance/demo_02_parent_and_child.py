# demo_02_parent_and_child.py
# ============================================================
# VIDEO DEMO — Parts 3 & 4
# Show: Define parent class LLM, create child classes,
# demonstrate method inheritance and lookup
# ============================================================

# -------------------------------------------------------
# STEP 1: The parent class — holds everything COMMON
# -------------------------------------------------------

class LLM:

    def __init__(self, api_key):
        self.api_key = api_key

    def list_models(self):
        print("Listing available models...")

    def generate(self):
        pass    # children will provide their own implementation

    def embed(self):
        pass    # children will provide their own implementation


# -------------------------------------------------------
# STEP 2: Child classes — inherit from LLM with (LLM)
# -------------------------------------------------------

class OpenAI(LLM):
    pass        # inherits EVERYTHING from LLM

class Claude(LLM):
    pass        # inherits EVERYTHING from LLM

class Ollama(LLM):
    pass        # inherits EVERYTHING from LLM


# -------------------------------------------------------
# STEP 3: Create objects — watch inherited methods work
# -------------------------------------------------------

print("=== Testing OpenAI ===")
openai_client = OpenAI("sk-mykey")
openai_client.list_models()          # never written in OpenAI — inherited from LLM
print("api_key:", openai_client.api_key)

print("\n=== Testing Claude ===")
claude_client = Claude("claude-key")
claude_client.list_models()          # also inherited
print("api_key:", claude_client.api_key)

print("\n=== Testing Ollama ===")
ollama_client = Ollama("no-key-needed")
ollama_client.list_models()          # also inherited

# -------------------------------------------------------
# PAUSE AND ASK:
# "Where is list_models() defined? Not in OpenAI. Not in Claude."
# "It came from LLM — the parent class."
# "This is inheritance."
#
# Python's method lookup order:
#   1. Look in the child class (OpenAI)
#   2. Not found? Look in the parent class (LLM)
#   3. Found? Run it.
# -------------------------------------------------------

print("\n=== Confirming they are independent objects ===")
print("openai_client is claude_client:", openai_client is claude_client)
print("Same class parent?", type(openai_client).__bases__, type(claude_client).__bases__)
