# Workflow and Agent Design

## Design Philosophy

The objective of the system is not to maximize the number of agents.

Instead, the objective is to decompose the incident investigation workflow into logical responsibilities while keeping the architecture understandable, maintainable, explainable, and extensible.

The design follows the principle:

> Use agents where reasoning is required.
>
> Use tools where data retrieval is required.
>
> Use workflow orchestration where coordination is required.

This separation reduces unnecessary complexity while enabling future growth.

---

# Design Evolution

The workflow evolved through several implementation phases.

## Phase 1

Simple investigation workflow:

```text
Incident
    ↓
Evidence Collection
    ↓
Investigation
    ↓
Recommendations
```

### Limitation

The workflow lacked retrieval validation, confidence validation, and governance controls.

---

## Phase 2

Historical retrieval introduced.

```text
Incident
    ↓
Evidence Collection
    ↓
Historical Retrieval
    ↓
Investigation
    ↓
Recommendations
```

### Limitation

Retrieval quality varied depending on incident wording.

---

## Phase 3

Multiple retrieval approaches introduced.

Implemented:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* BM25 Retrieval
* Embedding Retrieval
* Hybrid Retrieval

### Result

Improved retrieval quality and enabled objective benchmarking.

---

## Phase 4

Validation and governance added.

Implemented:

* Evidence Guardrail
* Confidence Guardrail
* Human Review Routing

### Result

Improved reliability and explainability.

---

# Current Workflow

The current implementation follows the workflow below.

```text
collect_evidence
        ↓

historical_search
        ↓

evidence_guardrail
        ↓

investigate
        ↓

confidence_guardrail
        ↓

        ├── confidence >= 0.70
        │       ↓
        │  knowledge_search
        │       ↓
        │ recommendations
        │
        └── confidence < 0.70
                ↓
           human_review
                ↓
          recommendations
```

The workflow uses conditional routing to support governance and human oversight.

---

# What Is A Tool?

A tool is a deterministic component that retrieves or processes information.

Examples:

* Read logs
* Retrieve metrics
* Load historical incidents
* Search knowledge bases
* Read runbooks

Tools do not perform reasoning.

They simply retrieve information.

Example:

```python
read_logs()
```

returns:

* Error messages
* Exceptions
* Operational events

without making conclusions.

---

# What Is An Agent?

An agent is a reasoning component that interprets information, generates hypotheses, evaluates evidence, and produces recommendations.

Agents may use tools but are responsible for reasoning rather than information retrieval.

---

# Tool Responsibilities

## Incident Reader

Purpose:

Retrieve incident details supplied to the workflow.

---

## Log Reader

Purpose:

Retrieve operational log evidence.

Outputs:

* Errors
* Exceptions
* Failure patterns

---

## Metrics Reader

Purpose:

Retrieve operational metric evidence.

Outputs:

* Utilization metrics
* Availability indicators
* Service health metrics

---

## Runbook Reader

Purpose:

Retrieve operational guidance.

Outputs:

* Troubleshooting procedures
* Operational best practices

---

## Historical Incident Loader

Purpose:

Load historical incident records used by retrieval systems.

---

## Knowledge Base Search

Purpose:

Retrieve supporting operational knowledge after investigation.

Used to generate recommendation rationale.

---

# Retrieval Layer

The project includes multiple retrieval strategies.

The purpose is both learning and evaluation.

---

## Exact Match Retrieval

Matches incidents using direct string comparison.

Strengths:

* Simple
* Explainable

Limitations:

* Poor recall

---

## Keyword Overlap Retrieval

Ranks incidents using overlapping keywords.

Strengths:

* Better recall than exact matching

Limitations:

* Weak semantic understanding

---

## BM25 Retrieval

Ranks incidents using probabilistic information retrieval techniques.

Strengths:

* Strong lexical matching
* Good ranking quality
* Widely used in enterprise search

---

## Embedding Retrieval

Uses semantic similarity to identify related incidents.

Strengths:

* Captures meaning
* Handles vocabulary variation

---

## Hybrid Retrieval

Combines BM25 and embedding retrieval.

Benefits:

* Improved recall
* Improved ranking quality
* Better robustness

---

# Retrieval Evaluation Framework

Retrieval quality is measured using:

## Recall@K

Measures whether relevant incidents are retrieved.

## Mean Reciprocal Rank (MRR)

Measures ranking quality.

The framework enables objective comparison across retrieval approaches.

---

# Agent Responsibilities

## Investigation Agent

Purpose:

Analyze evidence and generate root cause hypotheses.

Inputs:

* Log findings
* Metric findings
* Historical incidents
* Runbook findings

Outputs:

* Root cause hypothesis
* Confidence score
* Investigation summary

Responsibilities:

* Evidence interpretation
* Pattern recognition
* Hypothesis generation
* Confidence assessment

---

## Recommendation Agent

Purpose:

Generate recommended actions.

Inputs:

* Root cause hypothesis
* Investigation findings
* Knowledge base context (when available)

Outputs:

* Recommendations
* Recommendation rationale

Responsibilities:

* Action generation
* Action prioritization
* Recommendation support

---

# Guardrail Design

The project includes multiple validation layers.

---

## Evidence Guardrail

Purpose:

Validate investigation readiness.

Checks:

* Log evidence exists
* Metric evidence exists
* Historical incidents retrieved

The guardrail records validation outcomes within the shared investigation state.

Future versions may use validation outcomes to dynamically trigger additional evidence collection or human review.

---

## Confidence Guardrail

Purpose:

Validate confidence produced by the investigation agent.

Checks:

* Confidence threshold

If confidence falls below threshold:

```text
Route to Human Review
```

---

# Human Review Design

Human review acts as a governance checkpoint.

Current implementation:

* Dedicated workflow node
* Triggered when confidence falls below threshold

Future implementation may include:

* Approval UI
* ServiceNow approval workflows
* Slack approvals
* Ticket-based review systems

The objective is to ensure that operational decisions remain under human control.

---

# Why LangGraph?

The workflow requires:

* Shared state management
* Multi-step execution
* Workflow routing
* Human review checkpoints
* Extensibility

LangGraph provides:

* Explicit workflow orchestration
* State propagation
* Conditional routing
* Clear execution flow

These capabilities align naturally with incident investigation workflows.

---

# Workflow Observability

The workflow emits execution traces at every stage.

Current tracing includes:

* collect_evidence
* historical_search
* investigate
* confidence_guardrail
* knowledge_search
* human_review
* recommendations

This improves:

* Debugging
* Auditability
* Explainability

Future integrations may include:

* LangSmith
* OpenTelemetry
* Datadog

---

# Future Evolution

Potential future enhancements include:

## Incident Prioritization Agent

Determine urgency and escalation paths.

---

## Change Impact Analysis Agent

Correlate incidents with deployment activity.

---

## Risk Assessment Agent

Evaluate remediation risk before execution.

---

## Enterprise Integrations

Replace local simulation data with:

* Splunk
* Datadog
* ServiceNow
* Elasticsearch
* Confluence

without modifying workflow logic.

---

# Key Design Principle

Additional agents should only be introduced when they provide measurable architectural value.

The objective is not to maximize agent count.

The objective is to build a reliable, explainable, and governable investigation system.
