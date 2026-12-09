# V1 Architecture Checkpoint

## Purpose

This document captures the state of the project at the completion of the V1 implementation milestone.

The objective of V1 was to validate the core architecture for an AI-powered incident investigation copilot while maintaining a zero-cost, locally executable solution.

---

# V1 Objectives

The original objectives were:

* Establish workflow orchestration
* Design shared investigation state
* Implement operational tools
* Introduce AI-assisted investigation
* Support knowledge retrieval
* Demonstrate recommendation generation
* Build a foundation for future enterprise integrations

---

# Completed Components

## State Management

Implemented:

* InvestigationState
* WorkflowStatus
* IncidentSeverity

Capabilities:

* Incident submission
* Investigation execution
* Root cause display
* Confidence display
* Recommendation display

---

## Workflow Orchestration

Implemented using:

```text
LangGraph
```

Capabilities:

* Multi-step workflow execution
* State propagation
* Conditional routing
* Human review routing

Current workflow:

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

---

## Operational Tools

Implemented:

* Incident Reader
* Log Reader
* Metrics Reader
* Runbook Reader
* Historical Incident Loader
* Knowledge Base Search

Purpose:

Provide evidence collection capabilities while remaining independent of enterprise systems.

---

## Retrieval Layer

Implemented:

* BM25 Retrieval

Evaluated:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* Embedding Retrieval
* Hybrid Retrieval

Purpose:

Support retrieval of relevant historical incidents while enabling retrieval benchmarking and experimentation.

---

## Retrieval Evaluation Framework

Implemented:

* Recall@K
* Mean Reciprocal Rank (MRR)

Purpose:

Enable objective comparison of retrieval approaches.

---

## Investigation Agent

Implemented:

* Root cause generation
* Evidence interpretation
* Confidence assessment

Inputs:

* Logs
* Metrics
* Historical incidents
* Runbooks

Outputs:

* Root cause hypothesis
* Confidence score

---

## Recommendation Agent

Implemented:

* Recommendation generation
* Recommendation rationale

Inputs:

* Root cause hypothesis
* Investigation findings
* Knowledge base context (when available)

Outputs:

* Recommended actions

---

## Validation Layer

Implemented:

### Evidence Guardrail

Checks:

* Log evidence availability
* Metric evidence availability
* Historical incident retrieval

### Confidence Guardrail

Checks:

* Confidence threshold validation

Purpose:

Prevent low-quality investigations from progressing automatically.

---

## Human Review Routing

Implemented:

* Dedicated human review node

Purpose:

Provide governance and escalation capability when:

* Confidence falls below threshold

The current implementation uses a dedicated workflow node to simulate human review and escalation handling.

Future versions may expand routing criteria to include evidence validation outcomes and recommendation quality checks.

---

## Workflow Observability

Implemented:

```text
trace_step()
```

Capabilities:

* Workflow tracing
* Execution visibility
* Debugging support

---

## API Layer

Implemented using:

```text
FastAPI
```

Endpoints:

```text
POST /investigate
```

Purpose:

Expose investigation workflows through a REST API.

---

## User Interface

Implemented using:

```text
Gradio
```

Capabilities:

* Incident submission
* Investigation execution
* Root cause visualization
* Recommendation display

---

# Key Design Decisions

## Why Local Files?

Local files simulate enterprise systems while keeping the project:

* Zero cost
* Portable
* Easy to run

Examples include simulated:

* Splunk
* Datadog
* ServiceNow
* Confluence

data sources.

---

## Why Tool Abstraction?

Workflows interact with tools rather than vendor-specific systems.

Benefits:

* Loose coupling
* Easier testing
* Easier enterprise integration

Future systems can replace local files without changing workflow logic.

---

## Why Retrieval Evaluation?

Retrieval quality directly impacts investigation quality.

Rather than assuming retrieval effectiveness, the project includes measurable evaluation using:

* Recall@K
* MRR

This enables evidence-driven retrieval improvements.

---

## Why Human Review?

Operational recommendations can impact production systems.

Human review ensures:

* Governance
* Accountability
* Safety

before actions are taken.

---

## Why LangGraph?

The workflow requires:

* Shared state
* Conditional routing
* Multi-step execution
* Human review checkpoints

LangGraph provides these capabilities while keeping workflow logic explicit and explainable.

---

# V1 Success Criteria

The following objectives were achieved:

✅ Workflow orchestration

✅ Shared state management

✅ Historical retrieval

✅ Retrieval evaluation

✅ Investigation reasoning

✅ Recommendation generation

✅ Validation framework

✅ Human review routing

✅ API exposure

✅ User interface

---

# Current Limitations

The V1 implementation intentionally uses simulated enterprise systems.

Current limitations include:

* Local file-based evidence
* Mock knowledge base
* Simulated human review
* Limited incident dataset

These constraints were accepted to focus on architectural validation.

---

# Future Roadmap

## Enterprise Integrations

Potential integrations:

* Splunk
* Datadog
* ServiceNow
* Elasticsearch
* Confluence

---

## Observability Enhancements

Potential integrations:

* LangSmith
* OpenTelemetry
* Grafana
* Datadog

---

## Retrieval Enhancements

Potential additions:

* Vector databases
* Metadata filtering
* Reranking models

---

## Governance Enhancements

Potential additions:

* Approval workflows
* Reviewer interfaces
* Audit dashboards

---

# V1 Conclusion

The V1 implementation successfully validates the architecture for an AI-powered incident investigation copilot.

The project demonstrates:

* Workflow orchestration
* Agentic AI concepts
* Retrieval systems
* Guardrails
* Human-in-the-loop design
* API integration
* User interfaces

while preserving a clear path toward future enterprise-scale deployments.
