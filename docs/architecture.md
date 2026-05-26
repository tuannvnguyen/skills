# Architecture

The framework uses a layered multi-agent architecture built around an async orchestrator.

## Flow

1. **Task decomposition** converts a user prompt into granular `AtomicTask` instances.
2. **Dependency graph construction** groups those tasks into DAG execution levels.
3. **Dispatch and coordination** routes each task to a single-responsibility agent and executes each dependency level concurrently with `asyncio.gather`.
4. **Rendering pipeline** converts the processed view model into semantic HTML, applies a shared template, and runs an accessibility pass.
5. **Quality loop** runs all reviewer agents in parallel, aggregates feedback, applies automatic refinements, and repeats until consensus or the iteration cap is reached.

## Main Components

- `MainOrchestrator`: wires configuration, LangGraph workflow nodes, execution, and review iteration.
- `TaskDecomposer`: produces atomic pipeline tasks and shared metadata.
- `DependencyGraph`: validates the task DAG and returns dependency levels.
- `Coordinator`: executes each level concurrently while persisting task results.
- `MessageBus`, `StateStore`, `AgentRegistry`, `TaskQueue`: communication and coordination primitives.
- `FeedbackAggregator`, `IssueTracker`, `ConsensusManager`: higher-level feedback management.

## LangGraph Usage

`MainOrchestrator` builds a three-node LangGraph workflow (`decompose -> execute -> review`) when LangGraph is available. The graph keeps orchestration state explicit while the in-memory `StateStore` retains task outputs and reviewer feedback.
