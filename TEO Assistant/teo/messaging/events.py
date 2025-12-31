from dataclasses import dataclass

@dataclass
class UserInputEvent:
    text: str

@dataclass
class AssistantResponseEvent:
    text: str
