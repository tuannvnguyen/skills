import pytest

from src.orchestrator import MainOrchestrator


@pytest.mark.asyncio
async def test_orchestrator_reaches_consensus_within_iteration_budget():
    orchestrator = MainOrchestrator(max_iterations=5)
    result = await orchestrator.execute(
        "Design an HTML plan for a data pipeline with reviewers that must all approve before completion."
    )
    assert result.approved is True
    assert result.iterations <= 5
    assert len(result.review_feedback) == 5
    assert all(review.approved for review in result.review_feedback)
    assert any(issue["status"] == "resolved" for issue in result.issue_log)
    assert "Skip to content" in result.final_output
    assert 'aria-label="Workflow stages"' in result.final_output
