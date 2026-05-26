import pytest

from src.orchestrator import MainOrchestrator
from src.agents.quality_assurance.security_reviewer_agent import SecurityReviewerAgent


@pytest.mark.asyncio
async def test_rendered_output_escapes_prompt_content_and_adds_security_headers():
    orchestrator = MainOrchestrator(max_iterations=5)
    result = await orchestrator.execute("Render <script>alert(1)</script> safely inside the generated summary.")
    assert "<script>alert(1)</script>" not in result.final_output
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in result.final_output
    assert "Content-Security-Policy" in result.final_output


@pytest.mark.asyncio
async def test_security_reviewer_flags_missing_csp():
    reviewer = SecurityReviewerAgent(
        name="security_reviewer_agent",
        role="Security Reviewer",
        category="quality_assurance",
        capabilities=["security_review"],
    )

    class StubStateStore:
        async def get(self, key, default=None):
            return default

    feedback = await reviewer.review("<!DOCTYPE html><html><body><main>ok</main></body></html>", StubStateStore())
    assert feedback.approved is False
    assert any("content security policy" in issue.lower() for issue in feedback.issues)
