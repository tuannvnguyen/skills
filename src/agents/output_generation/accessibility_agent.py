from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class AccessibilityAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        document = (await state_store.get("task_results", {})).get(task.dependencies[0], "")
        updated = document.replace("<nav>", '<nav aria-label="Workflow stages">')
        if "skip-link" not in updated:
            updated = updated.replace(
                "<body>",
                '<body><a class="skip-link" href="#content">Skip to content</a>',
                1,
            )
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=updated)
