class MemoryManager:
    def __init__(self, repository, short_term_limit: int = 10):
        self.repository = repository
        self.short_term_limit = short_term_limit

    def remember(self, role: str, text: str):
        self.repository.save(role, text)

    def get_context(self) -> str:
        memories = self.repository.load_recent(self.short_term_limit)
        return "\n".join(f"{role}: {content}" for role, content in memories)

    def clear(self):
        self.repository.clear()
