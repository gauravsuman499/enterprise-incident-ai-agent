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

* Hybrid Retrieval (BM25 + Embeddings)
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
7. Investigation Agent
8. Validation Layer
9. Human Review Layer
10. Recommendation Layer
11. Final Investigation Report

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
│             Retrieval Layer                 │
├─────────────────────────────────────────────┤
│ BM25 Retriever                              │
│ Embedding Retriever                         │
│ Hybrid Retriever                            │
│ Retrieval Evaluation Framework              │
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
│ Action Recommendations                      │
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
* Incident description
* Severity level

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

## Retrieval Layer

Provides historical incident retrieval capabilities.

### BM25 Retrieval

Used for keyword and exact-match retrieval.

Strengths:

* Fast
* Explainable
* Effective for operational terminology

### Embedding Retrieval

Uses semantic similarity to identify related incidents.

Strengths:

* Captures meaning
* Handles vocabulary mismatch

### Hybrid Retrieval

Combines BM25 and embedding retrieval.

Benefits:

* Improved recall
* Improved ranking quality
* Better robustness

---

## Retrieval Evaluation Framework

The project includes a retrieval benchmarking framework.

Metrics include:

* Recall@K
* Mean Reciprocal Rank (MRR)

This enables objective comparison between:

* BM25 Retrieval
* Embedding Retrieval
* Hybrid Retrieval

---

## Evidence Guardrail

Validates evidence quality before investigation begins.

Checks include:

* Log evidence available
* Metrics evidence available
* Historical incidents retrieved

If validation fails:

* Workflow escalates to human review before recommendations are generated.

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

Human review is triggered when:

* Evidence validation fails
* Confidence falls below threshold

The current implementation simulates human review using a dedicated workflow node.

Future versions may integrate:

* Approval interfaces
* ServiceNow workflows
* Slack approvals
* Ticket-based review processes

This ensures final operational decisions remain under human control.

---

## Recommendation Agent

Generates remediation recommendations.

Responsibilities:

* Action generation
* Prioritization
* Recommendation rationale

Recommendations are grounded in:

* Historical incidents
* Knowledge base content
* Investigation findings

---

## Final Investigation Report

Produces structured investigation results containing:

* Root cause hypothesis
* Confidence score
* Evidence summary
* Historical incident references
* Recommended actions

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

# Workflow Observability

Workflow execution is traced at each stage.

Current tracing includes:

* collect_evidence
* historical_search
* investigate
* confidence_guardrail
* knowledge_search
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

* Root cause reasoning
* Confidence scores
* Recommendation rationale

---

## Governance

The system incorporates:

* Evidence validation
* Confidence validation
* Human review checkpoints

---

## Evaluation

Evaluation capabilities include:

* Retrieval benchmarking
* Recall measurement
* Ranking quality assessment

---

## Auditability

Workflow execution and validation outcomes can be logged for investigation traceability and future analysis.
