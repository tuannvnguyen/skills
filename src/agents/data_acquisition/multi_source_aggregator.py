from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class MultiSourceAggregator(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        results = await state_store.get("task_results", {})
        sources = [results[dependency] for dependency in task.dependencies if dependency in results]
        aggregated = {
            "prompt": task.metadata.get("prompt", ""),
            "keywords": task.metadata.get("keywords", []),
            "sources": sources,
            "observations": [
                observation
                for source in sources
                for observation in source.get("observations", [])
            ],
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=aggregated)
