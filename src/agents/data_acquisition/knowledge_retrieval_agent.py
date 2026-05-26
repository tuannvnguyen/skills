from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class KnowledgeRetrievalAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        prompt = task.metadata.get("prompt", "")
        keywords = task.metadata.get("keywords", [])
        source = task.metadata.get("source", "prompt")
        content = {
            "source": source,
            "prompt": prompt,
            "keywords": keywords,
            "observations": [
                f"Use async orchestration for {source}",
                "Keep agent responsibilities isolated",
                "Preserve deterministic HTML output",
            ],
        }
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=content)
