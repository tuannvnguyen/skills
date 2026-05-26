from __future__ import annotations

from src.agents.base_agent import BaseReviewAgent, ReviewFeedback


class PrincipalEngineerReviewer(BaseReviewAgent):
    async def review(self, html_document: str, state_store) -> ReviewFeedback:
        issues = []
        if "<!DOCTYPE html>" not in html_document:
            issues.append("Document type declaration is missing.")
        if "<main" not in html_document:
            issues.append("Semantic <main> landmark is missing.")
        return ReviewFeedback(
            reviewer=self.name,
            approved=not issues,
            issues=issues,
            suggestions=["Keep the pipeline nodes loosely coupled and deterministic."],
        )
