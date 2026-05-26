from __future__ import annotations

from src.agents.base_agent import BaseReviewAgent, ReviewFeedback


class PerformanceReviewerAgent(BaseReviewAgent):
    async def review(self, html_document: str, state_store) -> ReviewFeedback:
        issues = []
        if len(html_document) > 20000:
            issues.append("Rendered document is unexpectedly large for the generated summary.")
        if html_document.count("<section>") < 3:
            issues.append("Add distinct sections so the output remains easy to scan.")
        return ReviewFeedback(
            reviewer=self.name,
            approved=not issues,
            issues=issues,
            suggestions=["Prefer concise markup and reuse shared styles in the template."],
        )
