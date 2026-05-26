from __future__ import annotations

from src.agents.base_agent import ReviewFeedback


class ConsensusManager:
    def reached(self, feedback_items: list[ReviewFeedback]) -> bool:
        return bool(feedback_items) and all(item.approved for item in feedback_items)
