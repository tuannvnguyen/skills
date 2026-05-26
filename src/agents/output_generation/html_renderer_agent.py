from __future__ import annotations

from html import escape

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class HTMLRendererAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        view_model = (await state_store.get("task_results", {})).get(task.dependencies[0], {})
        sections = "".join(
            f"<section><h2>{escape(section['heading'])}</h2><p>{escape(section['content'])}</p></section>"
            for section in view_model.get("sections", [])
        )
        insights = "".join(f"<li>{escape(item)}</li>" for item in view_model.get("insights", []))
        checklist = "".join(f"<li>{escape(item)}</li>" for item in view_model.get("checklist", []))
        html_fragment = (
            f'<main id="content"><article><header><h1>{escape(view_model.get("title", "Multi-Agent Orchestration Plan"))}</h1>'
            f'<p>{escape(view_model.get("summary", ""))}</p></header>{sections}'
            f'<section><h2>Insights</h2><ul>{insights}</ul></section>'
            f'<section><h2>Delivery checklist</h2><ol>{checklist}</ol></section>'
            '</article></main>'
        )
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=html_fragment)
