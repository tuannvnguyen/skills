from __future__ import annotations

from src.agents.base_agent import AgentExecutionResult, AtomicTask, BaseAgent


class TemplateEngineAgent(BaseAgent):
    async def process(self, task: AtomicTask, state_store) -> AgentExecutionResult:
        html_fragment = (await state_store.get("task_results", {})).get(task.dependencies[0], "")
        document = f"""<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>Multi-Agent Orchestration Framework</title>
  <style>
    :root {{ color-scheme: light; font-family: Arial, sans-serif; }}
    body {{ margin: 0; background: #f5f7fb; color: #1f2933; }}
    main {{ max-width: 960px; margin: 0 auto; padding: 2rem; }}
    article {{ background: #ffffff; border-radius: 16px; padding: 2rem; box-shadow: 0 12px 32px rgba(15, 23, 42, 0.08); }}
    h1, h2 {{ color: #0f172a; }}
  </style>
</head>
<body>
  <nav>Workflow: acquire → process → render → review</nav>
  {html_fragment}
</body>
</html>"""
        return AgentExecutionResult(task_id=task.id, agent_name=self.name, output=document)
