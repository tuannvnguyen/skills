import asyncio

from src.orchestrator import MainOrchestrator


async def main() -> None:
    orchestrator = MainOrchestrator(max_iterations=5)
    prompt = (
        "Create an accessible HTML delivery plan that decomposes a prompt into atomic tasks, "
        "runs data acquisition in parallel, processes the data through normalization and analysis, "
        "and refines the output until principal, QA, UX, security, and performance reviewers agree."
    )
    result = await orchestrator.execute(prompt)
    print("Execution levels:", result.execution_levels)
    print("Consensus:", result.approved)
    print("Iterations:", result.iterations)


if __name__ == "__main__":
    asyncio.run(main())
