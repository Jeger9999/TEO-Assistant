from teo.messaging.events import AssistantResponseEvent

class Assistant:
    def __init__(self, memory, preferences, ai_client):
        self.memory = memory
        self.preferences = preferences
        self.ai = ai_client

    async def handle_user_input(self, event, bus):
        user_input = event.text

        self.memory.remember("User", user_input)

        context = self.memory.get_context()
        response = await self.ai.generate_response(user_input, context)

        self.memory.remember("TEO", response)

        await bus.publish(
            AssistantResponseEvent(text=response)
        )
