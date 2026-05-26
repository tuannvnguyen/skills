from __future__ import annotations

from dataclasses import asdict, dataclass

from src.agents.base_agent import ReviewFeedback


@dataclass(slots=True)
class TrackedIssue:
    reviewer: str
    description: str
    status: str = "open"


class IssueTracker:
    def __init__(self) -> None:
        self._issues: list[TrackedIssue] = []

    def record(self, feedback_items: list[ReviewFeedback]) -> None:
        for feedback in feedback_items:
            for issue in feedback.issues:
                self._issues.append(TrackedIssue(reviewer=feedback.reviewer, description=issue))

    def resolve(self, descriptions: list[str]) -> None:
        pending = set(descriptions)
        for issue in self._issues:
            if issue.description in pending:
                issue.status = "resolved"

    def export(self) -> list[dict[str, str]]:
        return [asdict(issue) for issue in self._issues]
