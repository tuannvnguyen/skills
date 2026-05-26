# Multi-Agent Orchestration Framework

A sophisticated multi-agent system that decomposes complex tasks, orchestrates specialized sub-agents through a data pipeline, and ensures quality through iterative feedback loops with principal-level reviewers.

## 🎯 Overview

This framework implements an intelligent task orchestration system where:

1. **Main Orchestrator** analyzes prompts and breaks them into atomic tasks
2. **Specialized Sub-Agents** handle specific responsibilities:
   - Data acquisition and validation
   - Normalization, mapping, and analysis
   - HTML rendering and templating
3. **Quality Assurance Agents** act as principal-level reviewers:
   - Principal Engineer (architecture & code quality)
   - Senior QA (testing & validation)
   - UX Reviewer (user experience)
   - Security Reviewer (security best practices)
   - Performance Reviewer (optimization)
4. **Feedback Loop** iterates until all agents reach consensus

## 🏗️ Architecture

```
User Prompt → Task Decomposition → Dependency Graph
                                          ↓
                    ┌─────────────────────┴─────────────────────┐
                    ↓                                             ↓
            Data Acquisition                             Parallel Processing
                    ↓                                             ↓
            Data Pipeline (Normalize → Map → Analyze)
                    ↓
            HTML Rendering & Templating
                    ↓
            Quality Review Loop (All Reviewer Agents)
                    ↓
            Feedback → Refinement → Re-review
                    ↓
            Consensus Check → Final Output
```

## 🚀 Features

- **Intelligent Task Decomposition**: LLM-powered analysis breaks complex prompts into micro-tasks
- **Dependency-Aware Execution**: DAG-based scheduling with parallel execution
- **Specialized Agent Roles**: Single-responsibility agents for each stage
- **Hierarchical Review System**: Principal-level agents provide expert feedback
- **Automatic Refinement**: Agents apply fixes based on feedback
- **Consensus Management**: All agents must approve before finalization
- **Extensible Architecture**: Easy to add new agent types

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/tuannvnguyen/skills.git
cd skills

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
export OPENAI_API_KEY="your-api-key-here"
```

## 🎮 Quick Start

```python
from src.orchestrator import MainOrchestrator
from src.utils.llm_client import LLMClient

# Initialize the orchestrator
orchestrator = MainOrchestrator(
    llm_client=LLMClient(),
    max_iterations=5
)

# Execute a task
result = await orchestrator.execute(
    "Create a dashboard showing sales data with charts and metrics"
)

print(result.final_output)
print(f"Consensus reached in {result.iterations} iterations")
```

## 📚 Documentation

- [Architecture Overview](docs/architecture.md)
- [Agent Development Guide](docs/agent_development.md)
- [Configuration Reference](docs/configuration.md)

## 🔧 Project Structure

```
skills/
├── config/              # Agent configurations and routing rules
├── src/
│   ├── orchestrator/    # Task decomposition and coordination
│   ├── agents/          # Specialized agent implementations
│   ├── communication/   # Message bus and state management
│   ├── feedback/        # Feedback aggregation and consensus
│   └── utils/           # Shared utilities
├── examples/            # Example workflows
├── docs/                # Documentation
└── tests/               # Unit and integration tests
```

## 🤝 Contributing

Contributions are welcome! Please read the contributing guidelines before getting started.

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

Built with LangGraph for workflow orchestration and OpenAI-compatible LLMs for intelligent task processing.
