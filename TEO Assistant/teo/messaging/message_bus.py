import asyncio
from collections import defaultdict

class MessageBus:
    def __init__(self):
        self._subscribers = defaultdict(list)
        self._queue = asyncio.Queue()

    def subscribe(self, event_type, handler):
        self._subscribers[event_type].append(handler)

    async def publish(self, event):
        await self._queue.put(event)

    async def start(self):
        while True:
            event = await self._queue.get()
            handlers = self._subscribers[type(event)]
            for handler in handlers:
                await handler(event)
