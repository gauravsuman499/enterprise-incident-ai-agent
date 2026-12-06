# V1 Architecture Checkpoint

## Completed Components

- Investigation State Model
- Evidence Collection Workflow
- Incident Reader Tool
- Log Reader Tool
- Metrics Reader Tool
- Runbook Reader Tool
- Knowledge Base
- Knowledge Retrieval Layer
- Investigation Agent
- Recommendation Agent

## Key Design Decisions

### Why Local Files?

Local files simulate enterprise systems such as:

- Splunk
- Datadog
- ServiceNow
- Confluence

while keeping the project zero-cost.

### Why Tool Abstraction?

Workflows interact with tools rather than data sources directly.

This enables future replacement of local files with enterprise APIs without changing orchestration logic.

### Why Deterministic Agents First?

The initial implementation validates:

- Workflow design
- State management
- Knowledge retrieval
- Agent interfaces

before introducing LLM-based reasoning.

## Next Milestones

1. Local LLM Integration (Ollama)
2. LLM-powered Recommendation Agent
3. LangGraph Orchestration
4. Human Review Workflow
5. Evaluation Framework
6. Advanced Retrieval (Hybrid Search)