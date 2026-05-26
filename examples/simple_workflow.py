import asyncio

from src.orchestrator import MainOrchestrator


async def main() -> None:
    orchestrator = MainOrchestrator(max_iterations=5)
    result = await orchestrator.execute(
        "Build a concise HTML summary for a multi-agent orchestration framework."
    )
    print(result.final_output)
    print(f"Approved: {result.approved} in {result.iterations} iteration(s)")


if __name__ == "__main__":
    asyncio.run(main())
