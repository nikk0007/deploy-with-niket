# demo_01_inheritance_failure.py
# ============================================================
# VIDEO DEMO — Parts 2 & 3
# Show: Why inheritance is the WRONG tool for an AI Agent.
# Demonstrate the is-a test failing live.
# ============================================================

# -------------------------------------------------------
# STEP 1: What if we tried to build Agent via inheritance?
# -------------------------------------------------------

class LLMBase:
    def generate(self, prompt):
        return f"LLM Response: {prompt}"

class Memory:
    def store(self, text): pass
    def retrieve(self, query): return ""

class Tool:
    def execute(self, input): return f"Tool result: {input}"

class Logger:
    def log(self, msg): print(f"[LOG] {msg}")


# ❌ This is the WRONG approach — inheriting from everything
class AgentWrong(LLMBase, Memory, Tool, Logger):
    pass


agent_wrong = AgentWrong()
print("=== Wrong approach: Agent inheriting from everything ===")
print("Agent created... but ask the is-a test:\n")


# -------------------------------------------------------
# STEP 2: Apply the is-a test — all fail
# -------------------------------------------------------

tests = [
    ("Agent", "LLM",    False),
    ("Agent", "Memory", False),
    ("Agent", "Tool",   False),
    ("Agent", "Logger", False),
]

print("IS-A Test Results:")
for subject, target, result in tests:
    marker = "✅" if result else "❌"
    verdict = "use inheritance" if result else "WRONG tool — use composition"
    print(f"  {subject} IS A {target}? {marker}  → {verdict}")

print()
print("All four fail the is-a test.")
print("None of these should be inheritance relationships.")
print("An Agent USES these things. It is not these things.")
print()


# -------------------------------------------------------
# STEP 3: Show the correct question to ask
# -------------------------------------------------------

has_a_tests = [
    ("Agent", "LLM",    True),
    ("Agent", "Memory", True),
    ("Agent", "Tools",  True),
    ("Agent", "Logger", True),
]

print("HAS-A Test Results (the correct relationship):")
for subject, target, result in has_a_tests:
    marker = "✅"
    print(f"  {subject} HAS A {target}? {marker}  → use Composition")

print()
print("All four pass the has-a test.")
print("Composition is the correct tool here.")
print("Next demo shows what that looks like.")
