
# 1. MEMORY CLASS

class Memory:
    def __init__(self):
        self.data = []

    def store(self, item):
        self.data.append(item)
        return f"Stored: {item}"

    def retrieve(self):
        return self.data

    def clear(self):
        self.data = []
        return "Memory cleared."


# 2. TOOL CLASS (Base + Child classes)

class Tool:
    def use(self, input_text):
        raise NotImplementedError("Tool must implement use() method.")


class SearchTool(Tool):
    def use(self, input_text):
        return f"Searching for '{input_text}' ... (fake search results)"


class SummaryTool(Tool):
    def use(self, input_text):
        return f"Summary: {input_text[:20]}..."  # fake summary


# 3. AGENT CLASS

class Agent:
    def __init__(self, name, role, memory, tools):
        self.name = name
        self.role = role
        self.memory = memory
        self.tools = tools  # list of Tool objects

    def think(self, input_text):
        return f"{self.name} is thinking about: {input_text}"

    def act(self, input_text):
        actions = []
        for tool in self.tools:
            result = tool.use(input_text)
            actions.append(result)
            self.memory.store(result)
        return actions

    def run(self, input_text):
        thoughts = self.think(input_text)
        actions = self.act(input_text)
        return {
            "thoughts": thoughts,
            "actions": actions,
            "memory": self.memory.retrieve()
        }

# EXECUTION / OUTPUT PART

memory = Memory()
tools = [SearchTool(), SummaryTool()]

agent = Agent(
    name="AIML Agent",
    role="Assistant",
    memory=memory,
    tools=tools
)

result = agent.run("Artificial Intelligence in Healthcare")
print(result)
