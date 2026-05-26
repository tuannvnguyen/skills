from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class NormalizationAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        validated = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        normalized = {
            "prompt": validated.get("prompt", "").strip(),
            "keywords": sorted(set(validated.get("keywords", []))),
            "observations": sorted(set(validated.get("observations", []))),
            "source_count": validated.get("source_count", 0),
            "is_valid": validated.get("is_valid", False),
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=normalized)
