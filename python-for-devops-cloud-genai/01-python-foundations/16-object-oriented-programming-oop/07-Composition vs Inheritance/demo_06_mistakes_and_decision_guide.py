# demo_06_mistakes_and_decision_guide.py
# ============================================================
# VIDEO DEMO — Mistakes + Decision Guide
# Show all three mistakes live, then print the decision guide
# ============================================================


# ===========================================================
# MISTAKE 1: Inheriting when you should compose
# ===========================================================

print("=== Mistake 1: Inheriting when has-a relationship exists ===\n")


class Memory:
    def store(self, text): pass
    def retrieve(self, query): return ""


class Logger:
    def log(self, msg): print(f"[LOG] {msg}")


class Database:
    def query(self, sql): return []


# ❌ WRONG — Deep multi-inheritance for a "has-a" situation
class AgentWrong(Memory, Logger, Database):
    def run(self, prompt):
        self.log(f"Running: {prompt}")
        context = self.retrieve(prompt)
        results = self.query(f"SELECT * FROM kb WHERE query='{prompt}'")
        return f"Response to: {prompt}"


# ✅ CORRECT — Composition
class AgentCorrect:
    def __init__(self, memory, logger, database):
        self.memory = memory
        self.logger = logger
        self.database = database

    def run(self, prompt):
        self.logger.log(f"Running: {prompt}")
        context = self.memory.retrieve(prompt)
        results = self.database.query(f"SELECT * FROM kb WHERE query='{prompt}'")
        return f"Response to: {prompt}"


print("Wrong:   class AgentWrong(Memory, Logger, Database): ...")
print("Correct: class AgentCorrect: ... with __init__(memory, logger, database)")
print()
print("Apply is-a test:")
print("  Agent IS A Memory?   ❌  → compose")
print("  Agent IS A Logger?   ❌  → compose")
print("  Agent IS A Database? ❌  → compose")
print()


# ===========================================================
# MISTAKE 2: Deep inheritance hierarchy instead of composition
# ===========================================================

print("=== Mistake 2: Deep inheritance hierarchy ===\n")


class BaseAgent: pass
class SmartAgent(BaseAgent): pass
class PlannerAgent(SmartAgent): pass
class ReasoningAgent(PlannerAgent): pass
class EnterpriseReasoningAgent(ReasoningAgent): pass


print("WRONG — 5-level deep hierarchy:")
print("  BaseAgent → SmartAgent → PlannerAgent → ReasoningAgent → EnterpriseReasoningAgent")
print()
print("Problems:")
print("  - Changing any level breaks everything below it")
print("  - Each level adds hidden assumptions")
print("  - Testing is extremely difficult")
print("  - No one can read this without tracing all 5 classes")
print()
print("CORRECT — compose the capabilities instead:")
print("  agent = Agent(llm=..., planner=Planner(), memory=..., tools=[...])")
print("  Capabilities are explicit. Swappable. Testable independently.")
print()


# ===========================================================
# MISTAKE 3: Missing composition opportunities
# ===========================================================

print("=== Mistake 3: Missing obvious composition opportunities ===\n")

print("WRONG — tightly coupled, everything hardcoded inside:")
wrong_code = """
class ReportGenerator:
    def generate(self, data):
        # hardcoded database — cannot swap
        import sqlite3
        conn = sqlite3.connect('reports.db')
        rows = conn.execute('SELECT * FROM data').fetchall()

        # hardcoded formatter — cannot swap
        output = ", ".join(str(r) for r in rows)
        return output
"""
print(wrong_code)

print("CORRECT — composed, each part swappable:")
correct_code = """
class ReportGenerator:
    def __init__(self, data_source, formatter):
        self.data_source = data_source     # swap DB, API, CSV
        self.formatter = formatter         # swap JSON, CSV, HTML

    def generate(self, query):
        data = self.data_source.fetch(query)
        return self.formatter.format(data)
"""
print(correct_code)
print("Swap to a different database? Pass a different data_source.")
print("Swap to JSON output? Pass a different formatter.")
print("Class never changes.\n")


# ===========================================================
# THE DECISION GUIDE — print as a reference table
# ===========================================================

print("=" * 60)
print("DECISION GUIDE: Composition vs Inheritance")
print("=" * 60)
print()

decisions = [
    ("X IS A Y?",                           "Inheritance"),
    ("X HAS A Y?",                          "Composition"),
    ("Need to swap implementations?",        "Composition"),
    ("Sharing common behavior?",             "Inheritance"),
    ("Building a large system?",             "Mostly Composition"),
    ("Small, stable hierarchy (2-3 levels)?","Inheritance"),
    ("Will this class change often?",        "Composition"),
]

for question, answer in decisions:
    print(f"  {question:<42} → {answer}")

print()
print("Real-world balance in modern Python:")
print("  ~80% Composition  |  ~20% Inheritance")
print()
print("Inheritance forms small stable foundations.")
print("Composition builds everything on top.")
