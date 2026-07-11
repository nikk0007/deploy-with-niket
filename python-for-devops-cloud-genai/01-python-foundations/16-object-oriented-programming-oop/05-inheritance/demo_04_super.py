# demo_04_super.py
# ============================================================
# VIDEO DEMO — Part 7 (CRITICAL DEMO OF THIS VIDEO)
# Show: What breaks WITHOUT super(), and the fix WITH super()
# Include a verbose trace to make the sequence visible
# ============================================================

# -------------------------------------------------------
# STEP 1: THE PROBLEM — child defines __init__, forgets parent
# -------------------------------------------------------

print("=== PROBLEM: Forgetting the parent's __init__ ===")


class LLMBroken:
    def __init__(self, api_key):
        self.api_key = api_key


class OpenAIBroken(LLMBroken):
    def __init__(self, api_key, model):
        self.model = model
        # super().__init__(api_key) is MISSING
        # api_key is NEVER set on this object


client_broken = OpenAIBroken("sk-key", "gpt-4o")
print("model:", client_broken.model)      # works

try:
    print("api_key:", client_broken.api_key)
except AttributeError as e:
    print("AttributeError:", e)
    print("The parent's __init__ never ran — api_key was never set.\n")


# -------------------------------------------------------
# STEP 2: THE FIX — super().__init__() calls the parent first
# -------------------------------------------------------

print("=== FIX: Using super().__init__() ===")


class LLM:
    def __init__(self, api_key):
        self.api_key = api_key

    def list_models(self):
        print("Listing models...")


class OpenAI(LLM):
    def __init__(self, api_key, model):
        super().__init__(api_key)   # run parent's __init__ first
        self.model = model          # then set child's own attributes

    def generate(self):
        print(f"Calling OpenAI API with model: {self.model}")


class Claude(LLM):
    def __init__(self, api_key, version):
        super().__init__(api_key)   # parent first
        self.version = version

    def generate(self):
        print(f"Calling Anthropic API with version: {self.version}")


openai = OpenAI("sk-mykey", "gpt-4o")
print("api_key:", openai.api_key)     # set by parent's __init__
print("model  :", openai.model)       # set by child's __init__
openai.generate()
openai.list_models()

print()
claude = Claude("claude-key", "claude-3-5-sonnet")
print("api_key :", claude.api_key)
print("version :", claude.version)
claude.generate()


# -------------------------------------------------------
# STEP 3: VERBOSE TRACE — make the sequence visible on screen
# -------------------------------------------------------

print("\n=== VERBOSE TRACE: Watch the sequence ===")


class LLMVerbose:
    def __init__(self, api_key):
        print("  [LLM.__init__] Setting api_key...")
        self.api_key = api_key
        print("  [LLM.__init__] Done.")


class OpenAIVerbose(LLMVerbose):
    def __init__(self, api_key, model):
        print("[OpenAI.__init__] Starting...")
        super().__init__(api_key)       # parent runs here
        print("[OpenAI.__init__] Now setting model...")
        self.model = model
        print("[OpenAI.__init__] Done.")


print("Creating OpenAIVerbose object:\n")
v = OpenAIVerbose("sk-key", "gpt-4o")
print(f"\nResult — api_key: {v.api_key}, model: {v.model}")

# -------------------------------------------------------
# TEACH:
# The sequence is always: parent first, child second.
# super().__init__() is the instruction that makes the parent run.
# Without it, the parent is skipped entirely.
# -------------------------------------------------------
