from __future__ import annotations

import asyncio
from copy import deepcopy
from typing import Any


class StateStore:
    def __init__(self) -> None:
        self._state: dict[str, Any] = {"task_results": {}, "reviews": []}
        self._lock = asyncio.Lock()

    async def set(self, key: str, value: Any) -> None:
        async with self._lock:
            self._state[key] = value

    async def get(self, key: str, default: Any = None) -> Any:
        async with self._lock:
            return deepcopy(self._state.get(key, default))

    async def update_task_result(self, task_id: str, result: Any) -> None:
        async with self._lock:
            self._state.setdefault("task_results", {})[task_id] = result

    async def append_review(self, review: Any) -> None:
        async with self._lock:
            self._state.setdefault("reviews", []).append(review)

    async def snapshot(self) -> dict[str, Any]:
        async with self._lock:
            return deepcopy(self._state)
