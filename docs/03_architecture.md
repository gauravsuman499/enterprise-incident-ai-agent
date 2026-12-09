# System Architecture

## Architectural Principles

The architecture is designed around the following principles:

1. Human-in-the-loop decision making
2. Evidence-based investigation
3. Separation of data access and reasoning
4. Modular and extensible components
5. Explainable investigation outcomes
6. Enterprise-ready governance and observability

---

## Architecture Evolution

The architecture evolved through several design iterations.

### Initial Approach

The original design focused on:

* Incident ingestion
* Log retrieval
* Root cause generation
* Recommendation generation

While functional, this approach lacked retrieval evaluation, validation controls, and governance mechanisms.

### Challenges Identified

During implementation several challenges emerged:

* Retrieval quality significantly impacts investigation quality.
* LLM-generated conclusions require validation.
* Missing evidence can lead to unreliable recommendations.
* Operational decisions should not be automated without oversight.
* Investigation workflows need observability and traceability.

### Final Design Decisions

To address these challenges, the architecture was expanded to include:

* BM25 Historical Retrieval
* Retrieval Evaluation Framework
* Evidence Guardrails
* Confidence Guardrails
* Human Review Routing
* Workflow Tracing
* API Layer
* Gradio User Interface

---

# High-Level Architecture

The system consists of the following major components:

1. Presentation Layer
2. Incident Intake
3. Investigation State
4. Workflow Orchestrator
5. Tools Layer
6. Retrieval Layer
7. Evidence Correlation Layer
8. Investigation Agent
9. Validation Layer
10. Human Review Layer
11. Recommendation Layer
12. Final Investigation Report

---

# Architecture Diagram

```text
┌─────────────────────────────────────────────┐
│                 Gradio UI                   │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│                FastAPI Layer                │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│               Incident Intake               │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│             Investigation State             │
├─────────────────────────────────────────────┤
│ Incident Details                            │
│ Evidence                                    │
│ Historical Findings                         │
│ Root Cause Hypothesis                       │
│ Confidence Score                            │
│ Recommendations                             │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│           LangGraph Workflow Engine         │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│                Tools Layer                  │
├─────────────────────────────────────────────┤
│ Incident Reader                             │
│ Log Reader                                  │
│ Metrics Reader                              │
│ Historical Incident Loader                  │
│ Runbook Reader                              │
│ Knowledge Base Search                       │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│          Historical Retrieval Layer         │
├─────────────────────────────────────────────┤
│ BM25 Retriever                              │
│ Top-K Historical Incidents                  │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│        Evidence Correlation Layer           │
├─────────────────────────────────────────────┤
│ Logs                                        │
│ Metrics                                     │
│ Runbooks                                    │
│ Historical Incidents                        │
│ Incident Context                            │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│             Evidence Guardrail              │
├─────────────────────────────────────────────┤
│ Log Validation                              │
│ Metrics Validation                          │
│ Historical Evidence Validation              │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│            Investigation Agent              │
├─────────────────────────────────────────────┤
│ Evidence Correlation                        │
│ Root Cause Generation                       │
│ Confidence Assessment                       │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│            Confidence Guardrail             │
├─────────────────────────────────────────────┤
│ Confidence Threshold Checks                 │
│ Escalation Rules                            │
└─────────────────────┬───────────────────────┘
                      │
             ┌────────┴────────┐
             │                 │
             ▼                 ▼

      Knowledge Search      Human Review

             │                 │
             └────────┬────────┘
                      ▼

┌─────────────────────────────────────────────┐
│          Recommendation Agent               │
├─────────────────────────────────────────────┤
│ Deterministic Recommendations               │
│ Recommendation Rationale                    │
└─────────────────────┬───────────────────────┘
                      │
                      ▼

┌─────────────────────────────────────────────┐
│         Final Investigation Report          │
└─────────────────────────────────────────────┘
```

---

# Component Responsibilities

## Presentation Layer

Provides user interaction capabilities.

### FastAPI

Responsibilities:

* REST API exposure
* Workflow invocation
* External integrations

### Gradio

Responsibilities:

* Investigation interface
* Result visualization
* Root cause display
* Recommendation display

---

## Incident Intake

Receives investigation requests and initializes workflow execution.

Examples:

* Incident ID
* Incident Description
* Severity Level

---

## Investigation State

Maintains shared workflow state across all workflow nodes.

Examples:

* Incident details
* Log findings
* Metric findings
* Historical incidents
* Runbook evidence
* Root cause hypotheses
* Confidence scores
* Recommendations
* Validation outcomes

---

## Workflow Orchestrator

Implemented using LangGraph.

Responsibilities:

* Node execution
* Workflow routing
* State propagation
* Human review routing

---

## Tools Layer

Provides access to operational evidence sources.

Current tools include:

* Incident Reader
* Log Reader
* Metrics Reader
* Runbook Reader
* Historical Incident Loader
* Knowledge Base Search

---

## Historical Retrieval Layer

Provides historical incident retrieval capabilities.

### Current Workflow Retrieval

Uses BM25 retrieval to identify the most relevant historical incidents.

Strengths:

* Explainable
* Fast
* Strong lexical matching
* Effective for operational terminology

---

## Retrieval Evaluation Framework

The project includes a retrieval benchmarking framework.

Evaluated approaches include:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* BM25 Retrieval
* Embedding Retrieval
* Hybrid Retrieval

Metrics include:

* Recall@K
* Mean Reciprocal Rank (MRR)

This enables objective comparison between retrieval approaches.

---

## Evidence Correlation Layer

Aggregates evidence from multiple operational sources into a unified investigation context.

Sources include:

* Logs
* Metrics
* Runbooks
* Historical Incidents

Responsibilities:

* Evidence aggregation
* Context construction
* Investigation preparation

---

## Evidence Guardrail

Validates evidence quality before investigation begins.

Checks include:

* Log evidence available
* Metrics evidence available
* Historical incidents retrieved

The guardrail records validation outcomes and evidence quality findings within the shared investigation state.

Future versions may use evidence validation outcomes to dynamically route investigations for human review or additional evidence collection.

---

## Investigation Agent

Performs reasoning over collected evidence.

Responsibilities:

* Evidence correlation
* Historical incident comparison
* Root cause generation
* Confidence assessment

---

## Confidence Guardrail

Validates confidence produced by the investigation agent.

Checks include:

* Confidence threshold evaluation
* Escalation decisions

Low-confidence investigations are routed to human review.

---

## Human Review Layer

Provides governance and operational oversight.

Human review is currently triggered when:

* Confidence falls below the configured threshold

The current implementation simulates human review using a dedicated workflow node.

Future versions may expand routing conditions to include:

* Evidence validation failures
* Recommendation quality concerns
* Governance policy requirements
* Regulatory approval workflows

This ensures final operational decisions remain under human control.

---

## Recommendation Agent

Generates remediation recommendations.

Current implementation uses deterministic decision rules based on:

* Root Cause Hypothesis
* Investigation Findings

Outputs include:

* Recommended Actions
* Recommendation Rationale

Future versions may incorporate knowledge-grounded recommendation generation.

---

## Final Investigation Report

Produces structured investigation results containing:

* Root Cause Hypothesis
* Confidence Score
* Evidence Summary
* Historical Incident References
* Recommended Actions

---

# Enterprise Integration Strategy

The architecture intentionally separates workflow logic from data-access implementations.

Current implementation uses local files to simulate enterprise systems.

Future integrations may include:

* Splunk
* Datadog
* ServiceNow
* Elasticsearch
* Confluence

Because workflow nodes depend on abstract tool interfaces, enterprise integrations can be added without changing workflow logic.

---

## Workflow Observability

Workflow execution is traced at each stage.

Current tracing includes:

* collect_evidence
* historical_search
* investigate
* confidence_guardrail
* knowledge_search
* human_review
* recommendations

Future observability integrations may include:

* LangSmith
* OpenTelemetry
* Datadog
* Grafana

---

# Cross-Cutting Concerns

## Explainability

The system provides:

* Root Cause Reasoning
* Confidence Scores
* Recommendation Rationale

---

## Governance

The system incorporates:

* Evidence Validation
* Confidence Validation
* Human Review Checkpoints

---

## Evaluation

Evaluation capabilities include:

* Retrieval Benchmarking
* Recall Measurement
* Ranking Quality Assessment

---

## Auditability

Workflow execution and validation outcomes can be logged for investigation traceability and future analysis.
