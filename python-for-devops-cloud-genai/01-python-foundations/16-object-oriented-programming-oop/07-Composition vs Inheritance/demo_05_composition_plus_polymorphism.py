# demo_05_composition_plus_polymorphism.py
# ============================================================
# VIDEO DEMO — Part 9
# Show: Composition + Polymorphism working together
# The complete picture — the final "aha" moment of the series
# ============================================================

from abc import ABC, abstractmethod


# -------------------------------------------------------
# POLYMORPHISM: LLM hierarchy (from Video 6)
# Each child is interchangeable — same interface
# -------------------------------------------------------

class LLM(ABC):
    @abstractmethod
    def generate(self, prompt) -> str: ...

    @abstractmethod
    def embed(self, text) -> str: ...


class OpenAI(LLM):
    def generate(self, prompt):
        return f"[OpenAI GPT-4o] {prompt}"

    def embed(self, text):
        return f"[OpenAI Embedding] {text}"


class Claude(LLM):
    def generate(self, prompt):
        return f"[Anthropic Claude] {prompt}"

    def embed(self, text):
        return f"[Claude Embedding] {text}"


class Ollama(LLM):
    def generate(self, prompt):
        return f"[Ollama llama3] {prompt}"

    def embed(self, text):
        return f"[Ollama Embedding] {text}"


# -------------------------------------------------------
# POLYMORPHISM: Memory hierarchy
# Each child is interchangeable — same interface
# -------------------------------------------------------

class Memory(ABC):
    @abstractmethod
    def store(self, text): ...

    @abstractmethod
    def retrieve(self, query) -> str: ...


class InMemory(Memory):
    def __init__(self):
        self._data = []

    def store(self, text):
        self._data.append(text)

    def retrieve(self, query):
        return f"[InMemory] {self._data[-1] if self._data else 'empty'}"


class RedisMemory(Memory):
    def __init__(self):
        self._data = []   # simulating Redis

    def store(self, text):
        self._data.append(text)
        print(f"  (Redis write: '{text[:25]}...')")

    def retrieve(self, query):
        return f"[Redis] {self._data[-1] if self._data else 'empty'}"


class VectorMemory(Memory):
    def __init__(self):
        self._data = []

    def store(self, text):
        self._data.append(text)

    def retrieve(self, query):
        return f"[Vector semantic match for '{query}']"


# -------------------------------------------------------
# COMPOSITION: Agent CONTAINS an LLM, Memory, Tools
# Does NOT inherit from any of them
# -------------------------------------------------------

class Tool:
    def __init__(self, name):
        self.name = name

    def execute(self, input):
        return f"[{self.name}] result"


class Agent:
    """
    Composition: Agent HAS an LLM, Memory, and Tools
    Polymorphism: any LLM or Memory implementation works here
    """

    def __init__(self, llm: LLM, memory: Memory, tools: list):
        self.llm = llm
        self.memory = memory
        self.tools = tools

    def run(self, prompt):
        context = self.memory.retrieve(prompt)
        full_prompt = f"{context}\n{prompt}"
        response = self.llm.generate(full_prompt)
        self.memory.store(response)
        return response

    def describe(self):
        return (
            f"Agent("
            f"llm={type(self.llm).__name__}, "
            f"memory={type(self.memory).__name__}, "
            f"tools={[type(t).__name__ for t in self.tools]})"
        )


# -------------------------------------------------------
# NOW ASSEMBLE: mix and match components freely
# -------------------------------------------------------

prompt = "How does Kubernetes handle node failure?"

print("=== Agent Configurations ===\n")

configs = [
    {
        "llm": OpenAI(),
        "memory": InMemory(),
        "tools": [Tool("Search"), Tool("Calculator")],
        "label": "Config 1: OpenAI + InMemory"
    },
    {
        "llm": Claude(),
        "memory": RedisMemory(),
        "tools": [Tool("Search")],
        "label": "Config 2: Claude + RedisMemory"
    },
    {
        "llm": Ollama(),
        "memory": VectorMemory(),
        "tools": [Tool("LocalSearch")],
        "label": "Config 3: Ollama + VectorMemory (local deployment)"
    },
]

for cfg in configs:
    agent = Agent(llm=cfg["llm"], memory=cfg["memory"], tools=cfg["tools"])
    print(f"--- {cfg['label']} ---")
    print(f"  {agent.describe()}")
    print(f"  Response: {agent.run(prompt)}")
    print()

# -------------------------------------------------------
# TEACH:
# Three completely different agent configurations.
# Polymorphism: any LLM, any Memory is accepted because
#   they all implement the same ABC interface.
# Composition: Agent class never changes — components swap freely.
#
# Together: open for extension, closed for modification.
# This is how LangChain, CrewAI, and AutoGen are built.
# -------------------------------------------------------

print("\n=== The Agent class itself ===")
print("Lines in Agent class: 14")
print("Times Agent class was modified to support 3 providers: 0")
print("This is the point.")
