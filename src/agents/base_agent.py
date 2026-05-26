from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AtomicTask:
    id: str
    name: str
    description: str
    task_type: str
    dependencies: list[str] = field(default_factory=list)
    priority: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class AgentExecutionResult:
    task_id: str
    agent_name: str
    output: Any
    success: bool = True
    issues: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ReviewFeedback:
    reviewer: str
    approved: bool
    issues: list[str] = field(default_factory=list)
    suggestions: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class OrchestrationResult:
    final_output: str
    tasks: list[AtomicTask]
    execution_order: list[str]
    execution_levels: list[list[str]]
    review_feedback: list[ReviewFeedback]
    iterations: int
    approved: bool
    state: dict[str, Any]
    issue_log: list[dict[str, Any]] = field(default_factory=list)


class BaseAgent(ABC):
    def __init__(
        self,
        name: str,
        role: str,
        category: str,
        capabilities: list[str],
        config: dict[str, Any] | None = None,
    ) -> None:
        self.name = name
        self.role = role
        self.category = category
        self.capabilities = capabilities
        self.config = config or {}

    def can_handle(self, task_type: str) -> bool:
        return task_type in self.capabilities

    @abstractmethod
    async def process(self, task: AtomicTask, state_store: Any) -> AgentExecutionResult:
        raise NotImplementedError


class BaseReviewAgent(BaseAgent, ABC):
    async def process(self, task: AtomicTask, state_store: Any) -> AgentExecutionResult:
        html_document = await state_store.get("current_output", "")
        feedback = await self.review(html_document, state_store)
        return AgentExecutionResult(
            task_id=task.id,
            agent_name=self.name,
            output=feedback,
            metadata={"approved": feedback.approved},
        )

    @abstractmethod
    async def review(self, html_document: str, state_store: Any) -> ReviewFeedback:
        raise NotImplementedError
