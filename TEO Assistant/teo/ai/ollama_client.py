import asyncio

class OllamaClient:
    def __init__(self, model="llama3"):
        self.model = model

    async def generate_response(self, prompt: str, context: str) -> str:
        await asyncio.sleep(0.5)  # Simula llamada async real
        return f"(Simulado) Respuesta a: {prompt}"
