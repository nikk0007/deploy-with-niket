# demo_03_framework_patterns.py
# ============================================================
# VIDEO DEMO — Part 6
# Show: Composition patterns modeled after LangChain,
# CrewAI, LangGraph, and AutoGen — simplified but structurally accurate
# ============================================================

# ===========================================================
# PATTERN 1: LangChain-style Chain
# A chain HAS a model, prompt, parser, and memory
# ===========================================================

class ChatModel:
    """Base class for all chat models"""
    def invoke(self, text):
        return f"[ChatModel] {text}"

class ChatOpenAI(ChatModel):
    def invoke(self, text):
        return f"[ChatOpenAI] {text}"

class ChatAnthropic(ChatModel):
    def invoke(self, text):
        return f"[ChatAnthropic] {text}"

class PromptTemplate:
    def __init__(self, template):
        self.template = template

    def format(self, **kwargs):
        result = self.template
        for key, value in kwargs.items():
            result = result.replace(f"{{{key}}}", value)
        return result

class OutputParser:
    def parse(self, text):
        return text.strip()

class ConversationMemory:
    def __init__(self):
        self._history = []

    def add(self, message):
        self._history.append(message)

    def get_history(self):
        return " | ".join(self._history[-3:])


class Chain:
    """LangChain-style: Chain HAS a model, prompt, parser, memory"""

    def __init__(self, llm, prompt, parser, memory):
        self.llm = llm
        self.prompt = prompt
        self.parser = parser
        self.memory = memory

    def run(self, **inputs):
        history = self.memory.get_history()
        formatted = self.prompt.format(**inputs)
        full_input = f"History: {history}\n{formatted}" if history else formatted
        raw = self.llm.invoke(full_input)
        result = self.parser.parse(raw)
        self.memory.add(result)
        return result


print("=== LangChain-style Chain ===")

chain = Chain(
    llm=ChatOpenAI(),
    prompt=PromptTemplate("Explain {topic} simply."),
    parser=OutputParser(),
    memory=ConversationMemory()
)

print(chain.run(topic="Docker"))
print(chain.run(topic="Kubernetes"))

# Swap to Anthropic — chain never changes
chain_claude = Chain(
    llm=ChatAnthropic(),        # ← only this swapped
    prompt=PromptTemplate("Explain {topic} simply."),
    parser=OutputParser(),
    memory=ConversationMemory()
)
print(chain_claude.run(topic="CI/CD"))


# ===========================================================
# PATTERN 2: CrewAI-style Crew
# A Crew HAS agents and tasks — it doesn't inherit from Agent
# ===========================================================

class CrewAgent:
    def __init__(self, role, llm):
        self.role = role
        self.llm = llm

    def execute(self, task):
        return f"[{self.role}] {self.llm.invoke(task)}"


class Task:
    def __init__(self, description, assigned_to):
        self.description = description
        self.assigned_to = assigned_to


class Crew:
    """Crew HAS agents and tasks"""

    def __init__(self, agents, tasks):
        self.agents = {a.role: a for a in agents}
        self.tasks = tasks

    def kickoff(self):
        results = []
        for task in self.tasks:
            agent = self.agents.get(task.assigned_to)
            if agent:
                result = agent.execute(task.description)
                results.append(result)
        return results


print("\n=== CrewAI-style Crew ===")

researcher = CrewAgent("Researcher", ChatOpenAI())
writer = CrewAgent("Writer", ChatAnthropic())

crew = Crew(
    agents=[researcher, writer],
    tasks=[
        Task("Research Kubernetes networking", "Researcher"),
        Task("Write a blog post on K8s networking", "Writer"),
    ]
)

for result in crew.kickoff():
    print(result)


# ===========================================================
# PATTERN 3: LangGraph-style Graph
# A Graph HAS nodes — nodes are independent objects
# ===========================================================

class Node:
    def __init__(self, name, processor):
        self.name = name
        self.processor = processor

    def process(self, state):
        result = self.processor(state)
        return result


class Graph:
    """Graph HAS nodes and edges — composition"""

    def __init__(self):
        self.nodes = {}
        self.edges = {}

    def add_node(self, name, processor):
        self.nodes[name] = Node(name, processor)

    def add_edge(self, from_node, to_node):
        self.edges[from_node] = to_node

    def run(self, start_node, initial_state):
        current = start_node
        state = initial_state
        visited = []
        while current and current in self.nodes:
            state = self.nodes[current].process(state)
            visited.append(current)
            current = self.edges.get(current)
        return state, visited


print("\n=== LangGraph-style Graph ===")

graph = Graph()
graph.add_node("fetch",    lambda s: s + " [fetched]")
graph.add_node("analyze",  lambda s: s + " [analyzed]")
graph.add_node("respond",  lambda s: s + " [responded]")

graph.add_edge("fetch", "analyze")
graph.add_edge("analyze", "respond")

result, path = graph.run("fetch", "User query: explain Docker")
print(f"Path: {path}")
print(f"Output: {result}")
