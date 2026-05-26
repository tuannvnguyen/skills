from __future__ import annotations

from src.agents.base_agent import BaseReviewAgent, ReviewFeedback


class SeniorQAAgent(BaseReviewAgent):
    async def review(self, html_document: str, state_store) -> ReviewFeedback:
        tasks = await state_store.get("tasks", [])
        issues = []
        if len(tasks) < 5:
            issues.append("Workflow should contain at least five atomic tasks.")
        if "Delivery checklist" not in html_document:
            issues.append("Rendered output is missing the delivery checklist section.")
        return ReviewFeedback(
            reviewer=self.name,
            approved=not issues,
            issues=issues,
            suggestions=["Keep targeted tests around dependency ordering and review consensus."],
        )
