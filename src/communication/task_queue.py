from __future__ import annotations

import asyncio
from itertools import count

from src.agents.base_agent import AtomicTask


class TaskQueue:
    def __init__(self) -> None:
        self._queue: asyncio.PriorityQueue[tuple[int, int, AtomicTask]] = asyncio.PriorityQueue()
        self._counter = count()

    async def put(self, task: AtomicTask) -> None:
        await self._queue.put((task.priority, next(self._counter), task))

    async def get(self) -> AtomicTask:
        _, _, task = await self._queue.get()
        return task

    def task_done(self) -> None:
        self._queue.task_done()

    def empty(self) -> bool:
        return self._queue.empty()
