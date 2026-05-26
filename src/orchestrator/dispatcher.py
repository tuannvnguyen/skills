from __future__ import annotations

from src.agents.base_agent import AtomicTask, BaseAgent
from src.communication.agent_registry import AgentRegistry


class Dispatcher:
    def __init__(self, registry: AgentRegistry, routing_rules: dict[str, str]) -> None:
        self.registry = registry
        self.routing_rules = routing_rules

    def dispatch(self, task: AtomicTask) -> BaseAgent:
        if task.task_type in self.routing_rules:
            return self.registry.get(self.routing_rules[task.task_type])
        matches = self.registry.find_for_task(task.task_type)
        if not matches:
            raise KeyError(f"No registered agent can handle task type: {task.task_type}")
        return matches[0]
