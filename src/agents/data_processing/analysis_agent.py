from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class AnalysisAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        mapped = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        analysis = {
            **mapped,
            "insights": [
                f"Identified {len(mapped.get('keywords', []))} unique requirement keywords.",
                "Independent acquisition tasks can run in parallel before aggregation.",
                "Reviewers should operate concurrently and gate final approval by consensus.",
            ],
            "metrics": {
                "keyword_count": len(mapped.get("keywords", [])),
                "section_count": len(mapped.get("sections", [])),
            },
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=analysis)
