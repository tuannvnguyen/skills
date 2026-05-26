from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class MappingAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        normalized = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        mapped = {
            "title": "Multi-Agent Orchestration Plan",
            "summary": normalized.get("prompt", ""),
            "sections": [
                {"heading": "Acquisition", "content": "Collect prompt, repository, and reference signals."},
                {"heading": "Processing", "content": "Normalize, map, analyze, and transform the working set."},
                {"heading": "Delivery", "content": "Render HTML, apply templates, and validate accessibility."},
            ],
            "keywords": normalized.get("keywords", []),
            "observations": normalized.get("observations", []),
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=mapped)
