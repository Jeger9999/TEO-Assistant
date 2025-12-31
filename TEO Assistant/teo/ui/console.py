import asyncio
from teo.messaging.events import UserInputEvent, AssistantResponseEvent

async def run_console(bus):
    print("TEO iniciado (modo consola async). Escribe 'salir'.")

    async def show_response(event):
        print("TEO:", event.text)

    bus.subscribe(AssistantResponseEvent, show_response)

    while True:
        user_input = await asyncio.to_thread(input, "Tú: ")
        if user_input.lower() == "salir":
            break
        await bus.publish(UserInputEvent(text=user_input))
