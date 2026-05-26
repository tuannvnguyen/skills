from __future__ import annotations

from typing import Iterable

from src.agents.base_agent import BaseAgent


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, BaseAgent] = {}

    def register(self, agent: BaseAgent) -> None:
        self._agents[agent.name] = agent

    def get(self, name: str) -> BaseAgent:
        return self._agents[name]

    def all(self) -> Iterable[BaseAgent]:
        return self._agents.values()

    def find_for_task(self, task_type: str) -> list[BaseAgent]:
        return [agent for agent in self._agents.values() if agent.can_handle(task_type)]
