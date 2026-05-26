from __future__ import annotations

from src.agents.base_agent import BaseReviewAgent, ReviewFeedback


class SecurityReviewerAgent(BaseReviewAgent):
    async def review(self, html_document: str, state_store) -> ReviewFeedback:
        lowered = html_document.lower()
        issues = []
        if "<script" in lowered or "javascript:" in lowered:
            issues.append("Unsafe script content detected in rendered HTML.")
        if "content-security-policy" not in lowered:
            issues.append("Add a content security policy to the HTML template.")
        return ReviewFeedback(
            reviewer=self.name,
            approved=not issues,
            issues=issues,
            suggestions=["Escape prompt content before rendering and apply a restrictive CSP."],
        )
