from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class TransformationAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        analysis = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        transformed = {
            "title": analysis.get("title", "Multi-Agent Orchestration Plan"),
            "summary": analysis.get("summary", ""),
            "sections": analysis.get("sections", []),
            "insights": analysis.get("insights", []),
            "checklist": [
                "Decompose prompts into atomic tasks",
                "Execute dependency levels concurrently where possible",
                "Require unanimous QA approval before final output",
            ],
            "metrics": analysis.get("metrics", {}),
            "keywords": analysis.get("keywords", []),
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=transformed)
