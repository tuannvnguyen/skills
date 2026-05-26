import pytest

from src.orchestrator import MainOrchestrator
from src.orchestrator.task_decomposer import TaskDecomposer
from src.utils.llm_client import LLMClient


@pytest.mark.asyncio
async def test_task_decomposer_creates_granular_parallelizable_tasks():
    tasks = await TaskDecomposer(LLMClient()).decompose(
        "Create an orchestration framework that gathers data, processes it, renders HTML, and reviews quality."
    )
    assert len(tasks) >= 10
    assert {task.id for task in tasks[:3]} == {
        "capture_prompt_requirements",
        "inspect_repository_context",
        "gather_reference_patterns",
    }
    aggregate_task = next(task for task in tasks if task.id == "aggregate_sources")
    assert len(aggregate_task.dependencies) == 3


@pytest.mark.asyncio
async def test_orchestrator_executes_parallel_levels_before_serial_pipeline():
    orchestrator = MainOrchestrator(max_iterations=5)
    result = await orchestrator.execute("Summarize the multi-agent framework as accessible HTML.")
    assert result.execution_levels[0] == [
        "capture_prompt_requirements",
        "gather_reference_patterns",
        "inspect_repository_context",
    ]
    assert result.execution_levels[-1] == ["run_accessibility_pass"]
    assert result.approved is True
