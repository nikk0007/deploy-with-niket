# demo_06_common_mistakes.py
# ============================================================
# VIDEO DEMO — Common Mistakes Section
# Show all four mistakes live with clear explanations
# ============================================================

from abc import ABC, abstractmethod


# ===========================================================
# MISTAKE 1: Thinking inheritance alone gives polymorphism
# ===========================================================

print("=== Mistake 1: Inheritance alone ≠ polymorphism ===\n")


class LLMBase:
    def generate(self, prompt):
        return "[LLMBase default] " + prompt


class OpenAINoOverride(LLMBase):
    pass   # no override — inherits but doesn't specialize


class ClaudeNoOverride(LLMBase):
    pass   # no override


models_no_override = [OpenAINoOverride(), ClaudeNoOverride()]

for model in models_no_override:
    print(model.generate("Explain Kubernetes"))

print()
print("Both print IDENTICAL output — the parent's default.")
print("Inheritance happened. Polymorphism did NOT.")
print("For polymorphism: each child must override generate() with its OWN version.\n")


# ===========================================================
# MISTAKE 2: Using ABC when you only have one class
# ===========================================================

print("=== Mistake 2: ABC when you have only one implementation ===\n")

# ❌ OVERKILL — single class, no future extensions planned
print("OVERKILL (don't do this for a single-use class):")
print("""
class LogFormatter(ABC):
    @abstractmethod
    def format(self, message): ...

class JSONFormatter(LogFormatter):
    def format(self, message):
        return '{\"log\": \"' + message + '\"}'
""")
print("If JSONFormatter is the only formatter you will ever write,")
print("ABC adds complexity with no benefit.\n")

# ✅ ABC is correct when multiple implementations are expected
print("CORRECT — use ABC when multiple implementations exist or are planned:")
print("""
class Notifier(ABC):
    @abstractmethod
    def send(self, message): ...   # Slack, Email, Teams, Discord all needed

class LLM(ABC):
    @abstractmethod
    def generate(self, prompt): ...  # OpenAI, Claude, Ollama all needed
""")


# ===========================================================
# MISTAKE 3: Thinking ABC provides implementation
# ===========================================================

print("=== Mistake 3: ABC is not an implementation ===\n")


class NotificationABC(ABC):

    @abstractmethod
    def send(self, message):
        pass    # ABC says this MUST exist — it does NOT say WHAT it does


class SlackBroken(NotificationABC):
    def send(self, message):
        # Developer must write the actual logic here
        # ABC gave no hints on HOW to implement this
        return f"[Slack] {message}"


s = SlackBroken()
print(s.send("Deploy complete"))
print("ABC defined the contract. SlackBroken filled in the actual work.")
print("ABC = what must exist. Child = how it works.\n")


# ===========================================================
# MISTAKE 4: Confusing overriding with overloading
# ===========================================================

print("=== Mistake 4: Overriding vs overloading ===\n")

print("Method OVERRIDING — child replaces parent's method:")
print("""
class LLM:
    def generate(self, prompt):
        return "[LLM default]"

class OpenAI(LLM):
    def generate(self, prompt):       # same name, same args — OVERRIDING
        return "[OpenAI] " + prompt
""")

print("Method OVERLOADING (Java style — does NOT work in Python):")
print("""
class Calculator:
    def add(self, a, b):        # Python keeps only the LAST definition
        return a + b

    def add(self, a, b, c):     # this REPLACES the previous add()
        return a + b + c

# In Python, the first add(a, b) is gone — only add(a, b, c) exists
# Python does not support traditional overloading
""")

print("In Python: focus on OVERRIDING, not overloading.")
print("Use *args or default arguments if you need flexible method signatures.\n")


# ===========================================================
# SUMMARY
# ===========================================================

print("=== Quick Summary ===")
print()
print("✅ Polymorphism needs BOTH inheritance AND method overriding")
print("✅ Use ABC when you genuinely expect multiple implementations")
print("✅ ABC defines the contract — children provide the code")
print("✅ Python has method overriding, not traditional overloading")
print()
print("❌ Inheritance alone does not give different behaviors")
print("❌ ABC for every single class is overkill")
print("❌ ABC does not generate any implementation for you")
print("❌ Do not try to overload methods Java-style in Python")
