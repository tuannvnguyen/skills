from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class DataValidatorAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        aggregated = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        sources = aggregated.get("sources", [])
        issues = [] if sources else ["No sources were collected before validation."]
        validated = dict(aggregated)
        validated["is_valid"] = not issues
        validated["source_count"] = len(sources)
        return AgentExecutionResult(
            task_id=task.id,
            agent_name=self.name,
            output=validated,
            success=not issues,
            issues=issues,
        )
