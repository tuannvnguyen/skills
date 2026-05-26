# Configuration Reference

## `config/system_config.yaml`

- `system.max_iterations`: maximum number of review/refinement cycles.
- `system.retry_limit`: reserved retry budget for transient agent failures.
- `system.llm.*`: OpenAI-compatible provider metadata.
- `system.orchestration.*`: communication and scheduling defaults.

## `config/routing_rules.yaml`

Maps each task type to the implementing agent name. Add a new route whenever a new task type is introduced.

## `config/agents/*.yaml`

Each file groups agents by category. A definition includes:

- `name`: registry key used by the dispatcher.
- `implementation`: Python class selector used during orchestrator bootstrapping.
- `role`: human-readable capability description.
- `category`: acquisition, processing, output generation, or quality assurance.
- `capabilities`: task families supported by the agent.
