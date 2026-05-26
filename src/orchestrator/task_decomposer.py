from __future__ import annotations

from src.agents.base_agent import AtomicTask
from src.utils.llm_client import LLMClient


class TaskDecomposer:
    def __init__(self, llm_client: LLMClient | None = None) -> None:
        self.llm_client = llm_client or LLMClient()

    async def decompose(self, prompt: str) -> list[AtomicTask]:
        llm_hints = await self.llm_client.generate_task_breakdown(prompt)
        shared_metadata = {"prompt": prompt, "keywords": llm_hints}
        return [
            AtomicTask(
                id="capture_prompt_requirements",
                name="Capture prompt requirements",
                description="Extract atomic requirements directly from the user prompt.",
                task_type="knowledge_retrieval",
                priority=1,
                metadata={**shared_metadata, "source": "prompt"},
            ),
            AtomicTask(
                id="inspect_repository_context",
                name="Inspect repository context",
                description="Read repository-level context and constraints.",
                task_type="knowledge_retrieval",
                priority=1,
                metadata={**shared_metadata, "source": "repository"},
            ),
            AtomicTask(
                id="gather_reference_patterns",
                name="Gather reference patterns",
                description="Collect implementation patterns and best-practice signals.",
                task_type="knowledge_retrieval",
                priority=1,
                metadata={**shared_metadata, "source": "reference_patterns"},
            ),
            AtomicTask(
                id="aggregate_sources",
                name="Aggregate multi-source knowledge",
                description="Merge all gathered context into a single working set.",
                task_type="multi_source_aggregation",
                dependencies=[
                    "capture_prompt_requirements",
                    "inspect_repository_context",
                    "gather_reference_patterns",
                ],
                priority=2,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="validate_inputs",
                name="Validate gathered data",
                description="Verify completeness and consistency before processing.",
                task_type="data_validation",
                dependencies=["aggregate_sources"],
                priority=3,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="normalize_data",
                name="Normalize data",
                description="Normalize collected information into a consistent schema.",
                task_type="normalization",
                dependencies=["validate_inputs"],
                priority=4,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="map_schema",
                name="Map schema",
                description="Map normalized data into the renderer schema.",
                task_type="mapping",
                dependencies=["normalize_data"],
                priority=5,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="analyze_requirements",
                name="Analyze requirements",
                description="Analyze the mapped data and prioritize output sections.",
                task_type="analysis",
                dependencies=["map_schema"],
                priority=6,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="transform_view_model",
                name="Transform view model",
                description="Apply business rules and produce a renderable view model.",
                task_type="transformation",
                dependencies=["analyze_requirements"],
                priority=7,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="render_html",
                name="Render HTML",
                description="Convert the view model into semantic HTML fragments.",
                task_type="html_rendering",
                dependencies=["transform_view_model"],
                priority=8,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="apply_template",
                name="Apply template",
                description="Wrap the HTML fragments in a styled page template.",
                task_type="templating",
                dependencies=["render_html"],
                priority=9,
                metadata=shared_metadata,
            ),
            AtomicTask(
                id="run_accessibility_pass",
                name="Run accessibility pass",
                description="Ensure semantic structure and WCAG-friendly markup.",
                task_type="accessibility",
                dependencies=["apply_template"],
                priority=10,
                metadata=shared_metadata,
            ),
        ]
