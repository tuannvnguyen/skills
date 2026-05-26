# Agent Development Guide

Agents inherit from `BaseAgent` or `BaseReviewAgent`.

## Implementing a processing agent

1. Declare the agent in `config/agents/*.yaml`.
2. Implement `process(self, task, state_store)` and return `AgentExecutionResult`.
3. Register a routing rule in `config/routing_rules.yaml` when the task type is new.

## Implementing a reviewer agent

1. Subclass `BaseReviewAgent`.
2. Implement `review(self, html_document, state_store)` and return `ReviewFeedback`.
3. Use deterministic checks so reviewer consensus remains stable across runs.

## Design guidance

- Keep agents stateless; read prior outputs from `StateStore`.
- Limit each agent to one responsibility and one task family.
- Escape dynamic content before generating HTML.
- Prefer async-friendly I/O and immutable outputs where practical.
