# Repository Structure and Implementation Plan

## Design Objective

The repository structure is organized around architectural responsibilities rather than technologies.

Each folder represents a logical responsibility within the investigation workflow.

---

## Repository Structure

```text
enterprise-ai-incident-agent/

├── agents/
├── tools/
├── workflows/
├── models/
├── guardrails/
├── evaluation/
├── api/
├── ui/
├── data/
├── tests/
├── docs/
├── README.md
└── requirements.txt
```

---

## Folder Responsibilities

### agents/

Contains reasoning components.

Examples:

* Investigation Agent
* Decision Support Agent

Responsibilities:

* Hypothesis generation
* Root cause analysis
* Recommendation generation

---

### tools/

Contains operational data access components.

Examples:

* Log Reader
* Metrics Reader
* Historical Incident Search
* Runbook Search

Responsibilities:

* Evidence retrieval
* Data access
* External system integration

---

### workflows/

Contains workflow orchestration logic.

Examples:

* LangGraph workflow definitions
* State transitions
* Human approval checkpoints

Responsibilities:

* Workflow execution
* State management
* Routing logic

---

### models/

Contains shared data models.

Examples:

* InvestigationState
* InvestigationReport
* Finding

Responsibilities:

* Data contracts
* State schemas
* Report schemas

---

### guardrails/

Contains input and output validation logic.

Examples:

* PII detection
* Prompt injection checks
* Validation rules

Responsibilities:

* Safety
* Governance
* Input validation

---

### evaluation/

Contains evaluation datasets and metrics.

Examples:

* Ground truth incidents
* Benchmark cases
* Evaluation scripts

Responsibilities:

* Quality measurement
* Regression testing
* Performance tracking

---

### api/

Contains FastAPI services.

Responsibilities:

* API endpoints
* Request handling
* Workflow invocation

---

### ui/

Contains user interfaces.

Initial implementation:

* Gradio

Responsibilities:

* Incident submission
* Investigation review
* Report visualization

---

### data/

Contains local development data.

Examples:

* Sample logs
* Sample metrics
* Sample incidents
* Sample runbooks

Responsibilities:

* Local testing
* Demonstrations
* Development support

---

### tests/

Contains automated tests.

Examples:

* Unit tests
* Workflow tests
* Guardrail tests

Responsibilities:

* Reliability
* Regression prevention
* Quality assurance

---

## Implementation Roadmap

### Phase 1

Foundation

* Repository setup
* Sample datasets
* Shared data models

### Phase 2

Tools

* Log Reader
* Metrics Reader
* Runbook Search
* Historical Incident Search

### Phase 3

Workflow

* Investigation State
* LangGraph workflow
* Tool integration

### Phase 4

Agents

* Investigation Agent
* Decision Support Agent

### Phase 5

Guardrails

* PII detection
* Prompt injection checks

### Phase 6

User Experience

* FastAPI
* Gradio

### Phase 7

Evaluation

* Test cases
* Investigation quality metrics
* Recommendation quality metrics

```
```