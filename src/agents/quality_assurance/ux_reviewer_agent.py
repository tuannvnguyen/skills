from __future__ import annotations

from src.agents.base_agent import BaseReviewAgent, ReviewFeedback


class UXReviewerAgent(BaseReviewAgent):
    async def review(self, html_document: str, state_store) -> ReviewFeedback:
        issues = []
        if "<h1>" not in html_document:
            issues.append("Primary page heading is missing.")
        if "Skip to content" not in html_document:
            issues.append("Skip link is missing for keyboard users.")
        return ReviewFeedback(
            reviewer=self.name,
            approved=not issues,
            issues=issues,
            suggestions=["Preserve clear headings and progressive disclosure in the final page."],
        )
