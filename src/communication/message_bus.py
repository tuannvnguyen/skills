from __future__ import annotations

import asyncio
from collections import defaultdict
from typing import Any, Awaitable, Callable


Subscriber = Callable[[dict[str, Any]], Awaitable[None]]


class MessageBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list[Subscriber]] = defaultdict(list)
        self._history: list[dict[str, Any]] = []
        self._lock = asyncio.Lock()

    async def publish(self, topic: str, payload: dict[str, Any]) -> None:
        async with self._lock:
            message = {"topic": topic, "payload": payload}
            self._history.append(message)
            subscribers = list(self._subscribers.get(topic, []))
        await asyncio.gather(*(subscriber(message) for subscriber in subscribers), return_exceptions=True)

    async def subscribe(self, topic: str, handler: Subscriber) -> None:
        async with self._lock:
            self._subscribers[topic].append(handler)

    async def history(self) -> list[dict[str, Any]]:
        async with self._lock:
            return list(self._history)
