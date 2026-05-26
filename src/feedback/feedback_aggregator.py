from __future__ import annotations

from src.agents.base_agent import ReviewFeedback


class FeedbackAggregator:
    def aggregate(self, feedback_items: list[ReviewFeedback]) -> dict[str, object]:
        issues = [issue for item in feedback_items for issue in item.issues]
        suggestions = [suggestion for item in feedback_items for suggestion in item.suggestions]
        return {
            "approved": all(item.approved for item in feedback_items),
            "reviewer_count": len(feedback_items),
            "issues": issues,
            "suggestions": suggestions,
        }
