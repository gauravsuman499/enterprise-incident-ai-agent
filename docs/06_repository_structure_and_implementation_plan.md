# Repository Structure and Implementation Guide

## Design Objective

The repository structure is organized around architectural responsibilities rather than technologies.

Each folder represents a logical responsibility within the incident investigation workflow.

This structure was intentionally designed to:

* Separate reasoning from retrieval
* Separate orchestration from implementation
* Improve maintainability
* Support future enterprise integrations
* Enable independent evolution of components

The repository mirrors the architecture described throughout the project documentation.

---

# Repository Structure

```text
enterprise-ai-incident-agent/

├── agents/
├── api/
├── data/
├── docs/
├── evaluation/
├── guardrails/
├── models/
├── retrievers/
├── tests/
├── tools/
├── ui/
├── utils/
├── workflows/
│
├── README.md
└── requirements.txt
```

---

# Architectural Mapping

The repository is organized around the major architectural layers.

```text
Presentation Layer
        │
        ├── api/
        └── ui/

Workflow Layer
        │
        └── workflows/

Reasoning Layer
        │
        └── agents/

Retrieval Layer
        │
        └── retrievers/

Validation Layer
        │
        └── guardrails/

State Layer
        │
        └── models/

Evidence Layer
        │
        └── tools/
```

---

# Folder Responsibilities

## agents/

Contains reasoning components.

Current implementations:

* Investigation Agent
* Recommendation Agent

Responsibilities:

* Root cause generation
* Investigation reasoning
* Confidence assessment
* Recommendation generation

---

## tools/

Contains evidence access and retrieval utilities.

Current implementations:

* Incident Reader
* Log Reader
* Metrics Reader
* Runbook Reader
* Historical Incident Loader
* Knowledge Base Search

Responsibilities:

* Evidence collection
* Knowledge retrieval
* Data access abstraction

The workflow interacts with tools rather than data sources directly.

This design simplifies future enterprise integrations.

---

## retrievers/

Contains retrieval implementations.

Current workflow implementation:

* BM25 Retriever

Additional retrieval approaches used for evaluation and experimentation:

* Exact Match Retriever
* Keyword Overlap Retriever
* Embedding Retriever
* Hybrid Retriever

Responsibilities:

* Historical incident retrieval
* Similarity search
* Retrieval experimentation
* Retrieval benchmarking

---

## workflows/

Contains LangGraph orchestration logic.

Current implementations:

* Workflow definitions
* Routing logic
* Human review routing
* Node execution flow

Responsibilities:

* Workflow execution
* State propagation
* Conditional routing
* Governance checkpoints

---

## models/

Contains shared data models.

Current implementations:

* InvestigationState
* WorkflowStatus
* IncidentSeverity

Responsibilities:

* Shared workflow state
* Data contracts
* State schemas

The InvestigationState acts as the central context object for workflow execution.

---

## guardrails/

Contains validation and governance logic.

Current implementations:

* Evidence Guardrail
* Confidence Guardrail

Responsibilities:

* Evidence validation
* Confidence validation
* Governance support

The guardrails record validation outcomes within the shared investigation state.

Human review routing is performed by the workflow layer based on validation results.

---

## evaluation/

Contains retrieval evaluation and benchmarking utilities.

Current implementations:

* Recall@K Evaluation
* Mean Reciprocal Rank (MRR)

Responsibilities:

* Retrieval benchmarking
* Performance comparison
* Quality measurement

The evaluation framework enables objective comparison across retrieval approaches.

---

## api/

Contains FastAPI services.

Current implementations:

* Investigation API
* Request schemas
* Response schemas

Responsibilities:

* Workflow invocation
* REST endpoints
* External integration layer

Example endpoint:

```text
POST /investigate
```

---

## ui/

Contains user-facing interfaces.

Current implementation:

* Gradio

Responsibilities:

* Incident submission
* Investigation visualization
* Recommendation review

The UI provides a lightweight demonstration interface for the workflow.

---

## utils/

Contains supporting utilities.

Current implementations:

* Workflow tracing

Responsibilities:

* Logging
* Observability
* Execution visibility

---

## data/

Contains local simulation data.

Examples:

* Sample incidents
* Logs
* Metrics
* Runbooks
* Knowledge base content

Purpose:

* Development
* Demonstrations
* Testing

The data layer simulates enterprise operational systems while keeping the project zero-cost.

---

## tests/

Contains automated validation and workflow tests.

Current implementations:

* LangGraph workflow tests

Responsibilities:

* Regression prevention
* Workflow validation
* Quality assurance

The testing layer can be expanded as additional retrieval, agent, and API capabilities are introduced.

---

## docs/

Contains architecture and design documentation.

Examples:

* Business problem
* Solution approach
* Architecture
* Workflow design
* Retrieval design

Purpose:

Document the evolution of the architecture and major design decisions.

---

# Why This Structure Was Chosen

Several alternatives were considered.

Examples:

* Technology-based organization
* Layer-based organization
* Domain-based organization

The final structure was chosen because it mirrors the architecture of the system.

Benefits include:

* Easier navigation
* Better separation of concerns
* Clear ownership boundaries
* Improved maintainability

---

# Implementation Evolution

The repository evolved through several stages.

---

## Phase 1

Foundation

Implemented:

* Repository structure
* Sample datasets
* Shared data models

---

## Phase 2

Evidence Collection

Implemented:

* Incident Reader
* Log Reader
* Metrics Reader
* Runbook Reader
* Historical Incident Loader

---

## Phase 3

Workflow Orchestration

Implemented:

* Investigation State
* LangGraph workflow
* State propagation

---

## Phase 4

Reasoning

Implemented:

* Investigation Agent
* Recommendation Agent

---

## Phase 5

Retrieval

Implemented:

* BM25 Retrieval
* Retrieval evaluation framework

Evaluated:

* Exact Match Retrieval
* Keyword Retrieval
* Embedding Retrieval
* Hybrid Retrieval

---

## Phase 6

Governance

Implemented:

* Evidence Guardrail
* Confidence Guardrail
* Human Review Routing

---

## Phase 7

Interfaces

Implemented:

* FastAPI
* Gradio

---

## Phase 8

Evaluation

Implemented:

* Recall@K
* MRR
* Retrieval benchmarking

---

# Future Expansion Areas

Potential future additions include:

## Enterprise Integrations

* Splunk
* Datadog
* ServiceNow
* Elasticsearch
* Confluence

---

## Observability

* LangSmith
* OpenTelemetry
* Grafana

---

## Governance

* Approval workflows
* Reviewer interfaces
* Audit dashboards

---

## Retrieval

* Vector databases
* Metadata filtering
* Reranking models

---

# Key Design Principle

The repository structure is designed so that each architectural concern can evolve independently.

Retrieval can improve without changing workflows.

Workflows can evolve without changing APIs.

Enterprise integrations can replace local files without changing agent logic.

This separation enables the project to scale from a local learning implementation to an enterprise-ready architecture while preserving maintainability and clarity.
