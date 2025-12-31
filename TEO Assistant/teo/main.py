import asyncio

from teo.config.loader import load_config
from teo.utils.logger import setup_logger

from teo.core.memory import MemoryManager
from teo.core.preferences import PreferenceManager
from teo.core.assistant import Assistant

from teo.ai.ollama_client import OllamaClient
from teo.infrastructure.memory_repository import MemoryRepository

from teo.messaging.message_bus import MessageBus
from teo.messaging.events import UserInputEvent

from teo.ui.console import run_console

async def main():
    config = load_config()
    logger = setup_logger()

    logger.info("Iniciando TEO async con MessageBus...")

    memory_repo = MemoryRepository()
    memory = MemoryManager(
        repository=memory_repo,
        short_term_limit=config["memory"]["short_term_limit"]
    )

    preferences = PreferenceManager()
    ai = OllamaClient(model=config["ai"]["model"])
    assistant = Assistant(memory, preferences, ai)

    bus = MessageBus()
    bus.subscribe(
        UserInputEvent,
        lambda event: assistant.handle_user_input(event, bus)
    )

    await asyncio.gather(
        bus.start(),
        run_console(bus)
    )

if __name__ == "__main__":
    asyncio.run(main())
