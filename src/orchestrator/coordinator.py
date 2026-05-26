from __future__ import annotations

import asyncio

from src.agents.base_agent import AgentExecutionResult, AtomicTask
from src.communication.message_bus import MessageBus
from src.communication.state_store import StateStore
from src.orchestrator.dependency_graph import DependencyGraph
from src.orchestrator.dispatcher import Dispatcher


class Coordinator:
    def __init__(
        self,
        dispatcher: Dispatcher,
        state_store: StateStore,
        message_bus: MessageBus,
        dependency_graph: DependencyGraph,
    ) -> None:
        self.dispatcher = dispatcher
        self.state_store = state_store
        self.message_bus = message_bus
        self.dependency_graph = dependency_graph

    async def execute(self, tasks: list[AtomicTask]) -> tuple[list[AgentExecutionResult], list[list[str]]]:
        self.dependency_graph.build(tasks)
        levels = self.dependency_graph.topological_levels()
        execution_results: list[AgentExecutionResult] = []
        execution_levels: list[list[str]] = []
        for level in levels:
            execution_levels.append([task.id for task in level])
            level_results = await asyncio.gather(*(self._execute_task(task) for task in level))
            execution_results.extend(level_results)
        return execution_results, execution_levels

    async def _execute_task(self, task: AtomicTask) -> AgentExecutionResult:
        agent = self.dispatcher.dispatch(task)
        await self.message_bus.publish("task.started", {"task_id": task.id, "agent": agent.name})
        result = await agent.process(task, self.state_store)
        await self.state_store.update_task_result(task.id, result.output)
        if task.task_type == "accessibility":
            await self.state_store.set("current_output", result.output)
        await self.message_bus.publish("task.completed", {"task_id": task.id, "agent": agent.name})
        return result
