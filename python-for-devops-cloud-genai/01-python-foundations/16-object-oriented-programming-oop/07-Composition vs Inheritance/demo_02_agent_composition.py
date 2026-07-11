# demo_02_agent_composition.py
# ============================================================
# VIDEO DEMO — Parts 4 & 5
# THE CORE DEMO OF THIS VIDEO
# Show: Build an Agent using composition — no inheritance
# Then swap every component and show the Agent never changes
# ============================================================

# -------------------------------------------------------
# STEP 1: Build the individual components
# -------------------------------------------------------

class LLM:
    """Base — children override generate()"""
    def generate(self, prompt):
        return f"[LLM Base] {prompt}"


class OpenAI(LLM):
    def generate(self, prompt):
        return f"[OpenAI GPT-4o] Responding to: '{prompt}'"


class Claude(LLM):
    def generate(self, prompt):
        return f"[Anthropic Claude] Responding to: '{prompt}'"


class Ollama(LLM):
    def generate(self, prompt):
        return f"[Ollama Local] Responding to: '{prompt}'"


class InMemory:
    def __init__(self):
        self._store = []

    def store(self, text):
        self._store.append(text)

    def retrieve(self, query):
        recent = self._store[-2:] if self._store else []
        return f"[InMemory context: {recent}]"


class RedisMemory:
    def __init__(self):
        self._store = []   # simulating Redis

    def store(self, text):
        self._store.append(text)
        print(f"  (Redis: stored '{text[:30]}...')")

    def retrieve(self, query):
        return f"[RedisMemory context: {self._store[-2:]}]"


class VectorMemory:
    def __init__(self):
        self._store = []

    def store(self, text):
        self._store.append(text)

    def retrieve(self, query):
        return f"[VectorMemory semantic context for: '{query}']"


class Planner:
    def create_plan(self, goal):
        return f"[Plan] Step 1: understand '{goal}'. Step 2: respond clearly."


class SearchTool:
    def execute(self, query):
        return f"[Search] Results for '{query}': ..."


class CalculatorTool:
    def execute(self, query):
        return f"[Calculator] Result for '{query}': 42"


# -------------------------------------------------------
# STEP 2: The Agent — built entirely through composition
# Notice: class Agent: (no parent class)
# -------------------------------------------------------

class Agent:

    def __init__(self, llm, memory, planner, tools):
        self.llm = llm
        self.memory = memory
        self.planner = planner
        self.tools = tools

    def run(self, prompt):
        context = self.memory.retrieve(prompt)
        plan = self.planner.create_plan(prompt)
        full_input = f"{context}\n{plan}\n{prompt}"
        response = self.llm.generate(full_input)
        self.memory.store(response)
        return response

    def show_config(self):
        print(f"  LLM     : {type(self.llm).__name__}")
        print(f"  Memory  : {type(self.memory).__name__}")
        print(f"  Planner : {type(self.planner).__name__}")
        print(f"  Tools   : {[type(t).__name__ for t in self.tools]}")


# -------------------------------------------------------
# STEP 3: Use it — and then SWAP components
# -------------------------------------------------------

prompt = "Explain Kubernetes in one line"

print("=== Version 1: OpenAI + InMemory ===")
agent = Agent(
    llm=OpenAI(),
    memory=InMemory(),
    planner=Planner(),
    tools=[SearchTool(), CalculatorTool()]
)
agent.show_config()
print(agent.run(prompt))


print("\n=== Version 2: Claude + InMemory (only llm changed) ===")
agent2 = Agent(
    llm=Claude(),           # ← only this changed
    memory=InMemory(),
    planner=Planner(),
    tools=[SearchTool(), CalculatorTool()]
)
agent2.show_config()
print(agent2.run(prompt))


print("\n=== Version 3: Ollama + RedisMemory (llm + memory changed) ===")
agent3 = Agent(
    llm=Ollama(),           # ← swapped
    memory=RedisMemory(),   # ← swapped
    planner=Planner(),
    tools=[SearchTool(), CalculatorTool()]
)
agent3.show_config()
print(agent3.run(prompt))


print("\n=== Version 4: OpenAI + VectorMemory ===")
agent4 = Agent(
    llm=OpenAI(),
    memory=VectorMemory(),  # ← swapped
    planner=Planner(),
    tools=[SearchTool(), CalculatorTool()]
)
agent4.show_config()
print(agent4.run(prompt))

# -------------------------------------------------------
# PAUSE AND ASK:
# "How many times did the Agent class change?"
# "Zero. Not once."
# "We assembled four different agents with four different
#  component combinations — Agent class was never touched."
# "This is the power of composition."
# -------------------------------------------------------
