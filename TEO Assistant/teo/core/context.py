class ContextManager:
    def __init__(self, memory):
        self.memory = memory

    def build_context(self) -> str:
        return self.memory.get_context()
