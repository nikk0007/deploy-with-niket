# demo_03_extending_and_overriding.py
# ============================================================
# VIDEO DEMO — Parts 5 & 6
# Show: Adding child-specific methods + Method Overriding
# ============================================================

class LLM:

    def __init__(self, api_key):
        self.api_key = api_key

    def list_models(self):
        print("Listing available models...")

    def generate(self):
        print("Generating response...")   # default — children will override this

    def embed(self):
        print("Creating embedding...")


# -------------------------------------------------------
# STEP 1: Extending — OpenAI has an extra unique method
# -------------------------------------------------------

class OpenAI(LLM):

    def generate_image(self):            # unique to OpenAI only
        print("Generating image with DALL-E...")


class Claude(LLM):
    pass   # no unique methods in this example


class Ollama(LLM):

    def run_local(self):                 # unique to Ollama only
        print("Running model locally on your machine...")


print("=== Extending: unique methods per provider ===")
openai = OpenAI("sk-key")
openai.list_models()          # inherited from LLM
openai.generate_image()       # OpenAI-specific

ollama = Ollama("local")
ollama.list_models()          # inherited from LLM
ollama.run_local()            # Ollama-specific

print()

# Does Claude have generate_image?
try:
    claude = Claude("claude-key")
    claude.generate_image()
except AttributeError as e:
    print("Claude.generate_image() →", e)
    print("(Claude never inherited this — it belongs only to OpenAI)")


# -------------------------------------------------------
# STEP 2: Method Overriding — child replaces parent's version
# -------------------------------------------------------

print("\n=== Method Overriding ===")


class OpenAIWithOverride(LLM):

    def generate(self):              # overrides LLM's generate()
        print("Calling OpenAI GPT API...")


class ClaudeWithOverride(LLM):

    def generate(self):              # overrides LLM's generate()
        print("Calling Anthropic Claude API...")


class OllamaWithOverride(LLM):

    def generate(self):              # overrides LLM's generate()
        print("Running local Ollama model...")


o = OpenAIWithOverride("sk-key")
c = ClaudeWithOverride("claude-key")
ol = OllamaWithOverride("local")

o.generate()    # Calling OpenAI GPT API...    (child's version wins)
c.generate()    # Calling Anthropic Claude API...
ol.generate()   # Running local Ollama model...

# -------------------------------------------------------
# PAUSE AND ASK:
# "Same method name: generate(). Three different outputs."
# "The child's version always takes priority over the parent's."
# "If the child doesn't override, the parent's version runs."
# (Hint at polymorphism: "agle video mein aur deeper jayenge isme")
# -------------------------------------------------------

# Prove that list_models (not overridden) still uses parent
print()
o.list_models()    # LLM's version — not overridden in OpenAIWithOverride
