from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

import yaml

from src.agents.base_agent import AtomicTask, OrchestrationResult, ReviewFeedback
from src.agents.data_acquisition import DataValidatorAgent, KnowledgeRetrievalAgent, MultiSourceAggregator
from src.agents.data_processing import AnalysisAgent, MappingAgent, NormalizationAgent, TransformationAgent
from src.agents.output_generation import AccessibilityAgent, HTMLRendererAgent, TemplateEngineAgent
from src.agents.quality_assurance import (
    PerformanceReviewerAgent,
    PrincipalEngineerReviewer,
    SecurityReviewerAgent,
    SeniorQAAgent,
    UXReviewerAgent,
)
from src.communication import AgentRegistry, MessageBus, StateStore
from src.feedback import ConsensusManager, FeedbackAggregator, IssueTracker
from src.orchestrator.coordinator import Coordinator
from src.orchestrator.dependency_graph import DependencyGraph
from src.orchestrator.dispatcher import Dispatcher
from src.orchestrator.task_decomposer import TaskDecomposer
from src.utils.llm_client import LLMClient
from src.utils.logger import get_logger

try:
    from langgraph.graph import END, StateGraph
except Exception:  # pragma: no cover - optional at import time during partial installs
    END = None
    StateGraph = None


class MainOrchestrator:
    def __init__(
        self,
        llm_client: LLMClient | None = None,
        max_iterations: int = 5,
        config_root: Path | None = None,
    ) -> None:
        self.logger = get_logger(self.__class__.__name__)
        self.llm_client = llm_client or LLMClient()
        self.max_iterations = max_iterations
        self.config_root = config_root or Path(__file__).resolve().parents[2] / "config"
        self.system_config = self._load_yaml(self.config_root / "system_config.yaml")
        self.routing_rules = self._load_yaml(self.config_root / "routing_rules.yaml").get("routing", {})
        self.state_store = StateStore()
        self.message_bus = MessageBus()
        self.registry = AgentRegistry()
        self.feedback_aggregator = FeedbackAggregator()
        self.issue_tracker = IssueTracker()
        self.consensus_manager = ConsensusManager()
        self.decomposer = TaskDecomposer(self.llm_client)
        self.dependency_graph = DependencyGraph()
        self.dispatcher = Dispatcher(self.registry, self.routing_rules)
        self.coordinator = Coordinator(
            dispatcher=self.dispatcher,
            state_store=self.state_store,
            message_bus=self.message_bus,
            dependency_graph=self.dependency_graph,
        )
        self.review_agents = self._register_agents()
        self.workflow = self._build_workflow_graph()

    async def execute(self, prompt: str) -> OrchestrationResult:
        self._reset_runtime_state()
        await self.state_store.set("prompt", prompt)
        workflow_state = await self._manual_execute(prompt)
        tasks: list[AtomicTask] = workflow_state["tasks"]
        review_feedback: list[ReviewFeedback] = workflow_state["review_feedback"]
        state = await self.state_store.snapshot()
        return OrchestrationResult(
            final_output=workflow_state["final_output"],
            tasks=tasks,
            execution_order=[task_id for level in workflow_state["execution_levels"] for task_id in level],
            execution_levels=workflow_state["execution_levels"],
            review_feedback=review_feedback,
            iterations=workflow_state["iterations"],
            approved=workflow_state["approved"],
            state=state,
            issue_log=self.issue_tracker.export(),
        )

    def _reset_runtime_state(self) -> None:
        self.state_store = StateStore()
        self.message_bus = MessageBus()
        self.issue_tracker = IssueTracker()
        self.coordinator.state_store = self.state_store
        self.coordinator.message_bus = self.message_bus

    async def _manual_execute(self, prompt: str) -> dict[str, Any]:
        state: dict[str, Any] = {"prompt": prompt}
        state.update(await self._decompose_node(state))
        state.update(await self._execute_node(state))
        state.update(await self._review_node(state))
        return state

    def _build_workflow_graph(self):
        if StateGraph is None or END is None:
            return None
        workflow = StateGraph(dict)
        workflow.add_node("decompose", self._decompose_node)
        workflow.add_node("execute", self._execute_node)
        workflow.add_node("review", self._review_node)
        workflow.set_entry_point("decompose")
        workflow.add_edge("decompose", "execute")
        workflow.add_edge("execute", "review")
        workflow.add_edge("review", END)
        return workflow.compile()

    async def _decompose_node(self, state: dict[str, Any]) -> dict[str, Any]:
        tasks = await self.decomposer.decompose(state["prompt"])
        await self.state_store.set("tasks", tasks)
        return {"tasks": tasks}

    async def _execute_node(self, state: dict[str, Any]) -> dict[str, Any]:
        execution_results, execution_levels = await self.coordinator.execute(state["tasks"])
        current_output = (await self.state_store.get("task_results", {})).get("run_accessibility_pass", "")
        return {
            "execution_results": execution_results,
            "execution_levels": execution_levels,
            "current_output": current_output,
        }

    async def _review_node(self, state: dict[str, Any]) -> dict[str, Any]:
        current_output = state["current_output"]
        review_feedback: list[ReviewFeedback] = []
        iterations = 0
        approved = False
        while iterations < self.max_iterations:
            iterations += 1
            review_feedback = await asyncio.gather(
                *(agent.review(current_output, self.state_store) for agent in self.review_agents)
            )
            self.issue_tracker.record(review_feedback)
            aggregated = self.feedback_aggregator.aggregate(review_feedback)
            if self.consensus_manager.reached(review_feedback):
                approved = True
                break
            current_output = self._apply_refinements(current_output, aggregated["issues"])
            self.issue_tracker.resolve(list(aggregated["issues"]))
            await self.state_store.set("current_output", current_output)
        await self.state_store.set("reviews", review_feedback)
        await self.state_store.set("current_output", current_output)
        return {
            "review_feedback": review_feedback,
            "iterations": iterations,
            "approved": approved,
            "final_output": current_output,
        }

    def _apply_refinements(self, html_document: str, issues: list[str]) -> str:
        updated = html_document
        lowered_issues = " | ".join(issue.lower() for issue in issues)
        if "content security policy" in lowered_issues and "content-security-policy" not in updated.lower():
            updated = updated.replace(
                '<meta name="viewport" content="width=device-width, initial-scale=1" />',
                '<meta name="viewport" content="width=device-width, initial-scale=1" />\n'
                '  <meta http-equiv="Content-Security-Policy" '
                'content="default-src \'self\'; style-src \'self\' \'unsafe-inline\'" />',
                1,
            )
        if "skip link" in lowered_issues and "Skip to content" not in updated:
            updated = updated.replace("<body>", '<body><a class="skip-link" href="#content">Skip to content</a>', 1)
        if "semantic <main>" in lowered_issues and "<main" not in updated:
            updated = updated.replace("<body>", '<body><main id="content">', 1).replace("</body>", "</main></body>", 1)
        if "primary page heading" in lowered_issues and "<h1>" not in updated:
            updated = updated.replace("<article>", "<article><h1>Multi-Agent Orchestration Plan</h1>", 1)
        return updated

    def _load_yaml(self, path: Path) -> dict[str, Any]:
        with path.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle) or {}

    def _register_agents(self):
        agent_definitions = []
        for definition_file in sorted((self.config_root / "agents").glob("*.yaml")):
            loaded = self._load_yaml(definition_file)
            agent_definitions.extend(loaded.get("agents", []))
        agent_map = {
            "knowledge_retrieval_agent": KnowledgeRetrievalAgent,
            "multi_source_aggregator": MultiSourceAggregator,
            "data_validator_agent": DataValidatorAgent,
            "normalization_agent": NormalizationAgent,
            "mapping_agent": MappingAgent,
            "analysis_agent": AnalysisAgent,
            "transformation_agent": TransformationAgent,
            "html_renderer_agent": HTMLRendererAgent,
            "template_engine_agent": TemplateEngineAgent,
            "accessibility_agent": AccessibilityAgent,
            "principal_engineer_reviewer": PrincipalEngineerReviewer,
            "senior_qa_agent": SeniorQAAgent,
            "ux_reviewer_agent": UXReviewerAgent,
            "security_reviewer_agent": SecurityReviewerAgent,
            "performance_reviewer_agent": PerformanceReviewerAgent,
        }
        review_agents = []
        for definition in agent_definitions:
            agent_class = agent_map[definition["implementation"]]
            agent = agent_class(
                name=definition["name"],
                role=definition["role"],
                category=definition["category"],
                capabilities=definition["capabilities"],
                config=definition,
            )
            self.registry.register(agent)
            if definition["category"] == "quality_assurance":
                review_agents.append(agent)
        return review_agents
