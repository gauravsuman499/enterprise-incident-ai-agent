# Enterprise AI Incident Investigation Copilot

## Overview

Large enterprises operate hundreds of business-critical applications and services. When production incidents occur, engineers often spend significant time gathering information from logs, metrics, historical incidents, operational runbooks, dashboards, and knowledge repositories before they can identify likely root causes and determine remediation actions.

This project explores how an AI-powered Incident Investigation Copilot can assist engineers throughout the investigation lifecycle by automating evidence gathering, retrieval, investigation reasoning, recommendation generation, validation, and human-reviewed decision support.

The solution is intentionally designed as a workflow-oriented AI system that combines:

* Agentic AI
* Workflow Orchestration
* Tool Calling
* Retrieval Systems
* Shared State Management
* Human-in-the-Loop Governance
* Responsible AI Guardrails

The objective is not to automate operational decisions.

The objective is to accelerate incident investigations while maintaining transparency, explainability, and human oversight.

---

# Why This Project?

Many AI projects focus on:

* Chatbots
* Question Answering
* Generic RAG Systems

This project focuses on a realistic enterprise operational problem:

> How can AI assist engineers during incident investigations without removing human oversight?

The project demonstrates practical AI engineering concepts including:

* Workflow design
* Retrieval systems
* State management
* Agent design
* Validation frameworks
* Human review workflows
* Enterprise architecture thinking

---

# Business Problem

A typical production incident investigation requires engineers to:

1. Review incident details.
2. Search application and infrastructure logs.
3. Analyze operational metrics.
4. Search historical incidents.
5. Search runbooks and knowledge bases.
6. Correlate findings across systems.
7. Generate root cause hypotheses.
8. Determine remediation actions.

These activities are often performed manually across multiple disconnected systems, leading to:

* Increased Mean Time To Resolution (MTTR)
* Investigation inconsistency
* Operational inefficiencies
* Dependence on tribal knowledge
* Slow onboarding of new engineers

---

# Solution Approach

The project implements a workflow-oriented incident investigation system.

```text
Incident Intake
        ↓

Evidence Collection
        ↓

Historical Retrieval
        ↓

Evidence Validation
        ↓

Investigation
        ↓

Confidence Validation
        ↓

Knowledge Retrieval
        ↓

Recommendations
        ↓

Human Review
```

The workflow mirrors how real-world enterprise investigations are typically performed.

---

# Core Architectural Decisions

## Why Not Classification?

Classification models can categorize incidents but cannot perform investigation, evidence correlation, root cause analysis, or recommendation generation.

---

## Why Not RAG Alone?

RAG is valuable for retrieving operational knowledge but cannot independently analyze logs, metrics, and operational signals.

---

## Why Workflow-Oriented AI?

Incident investigations are naturally multi-step processes.

A workflow-oriented architecture provides:

* Better explainability
* Better governance
* Better observability
* Human review checkpoints
* Clear separation of responsibilities

---

## Why Human-in-the-Loop?

Operational actions can impact production systems.

Final operational decisions remain under human control to improve:

* Safety
* Governance
* Accountability

---

# Solution Approach

The project implements a workflow-oriented incident investigation system.

```text
Incident Intake
        ↓

Evidence Collection
        ↓

Historical Retrieval (BM25)
        ↓

Evidence Guardrail
        ↓

LLM Investigation Agent
        ↓

Confidence Guardrail
        ↓

        ├── Confidence >= 0.70
        │       ↓
        │  Knowledge Base Search
        │       ↓
        │ Recommendation Agent
        │
        └── Confidence < 0.70
                ↓
           Human Review
                ↓
        Recommendation Agent
```

The workflow mirrors how real-world enterprise investigations are typically performed while incorporating validation checkpoints and conditional human review routing.

Detailed architecture documentation is available in the `docs/` directory.

---

# Core Concepts Demonstrated

## Agentic AI

Specialized reasoning components with clearly defined responsibilities.

---

## Workflow Orchestration

Multi-step investigation workflows coordinated using LangGraph.

---

## Shared State Management

Investigation context is maintained throughout workflow execution.

---

## Retrieval Systems

Multiple retrieval strategies have been implemented and evaluated.

Current workflow retrieval:

* BM25 Retrieval

Evaluated approaches:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* Embedding Retrieval
* Hybrid Retrieval

---

## Retrieval Evaluation

The project includes objective retrieval benchmarking.

Metrics:

* Recall@K
* Mean Reciprocal Rank (MRR)

---

## Human-in-the-Loop Systems

Low-confidence investigations can be routed to a human review path before recommendations are generated.

This allows the workflow to incorporate human oversight when confidence thresholds are not met while still enabling efficient automation for high-confidence investigations.

Current routing logic:

```text
Confidence Guardrail
        │
        ├── Confidence >= 0.70
        │       ↓
        │  Knowledge Base Search
        │       ↓
        │ Recommendation Agent
        │
        └── Confidence < 0.70
                ↓
           Human Review
                ↓
        Recommendation Agent
```

---

## Responsible AI

The workflow incorporates:

* Evidence validation
* Confidence validation
* Human review routing

to improve reliability and governance.

---

# Technology Stack

## AI & Orchestration

* LangGraph
* Ollama
* Qwen 3 / Llama 3.1

---

## Retrieval

* rank-bm25
* Sentence Transformers
* FAISS

---

## Backend

* FastAPI

---

## User Interface

* Gradio

---

## Development

* Python
* Git
* GitHub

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

├── README.md
└── requirements.txt
```

---

# Current Implementation Status

## End-to-End Workflow

The current implementation executes the following investigation workflow:

```text
Incident Intake
        ↓

Evidence Collection
    • Incident Reader
    • Log Reader
    • Metrics Reader
    • Runbook Reader

        ↓

BM25 Historical Retrieval

        ↓

Evidence Guardrail

        ↓

LLM Investigation Agent
    • Root Cause Analysis
    • Confidence Assessment

        ↓

Confidence Guardrail

        ↓

Knowledge Base Search

        ↓

Recommendation Agent

        ↓

Final Investigation Report
```

Low-confidence investigations can be routed to a human review path before recommendations are generated.

---

## Completed

### Workflow

* LangGraph orchestration
* Conditional routing
* Human review routing

### State Management

* InvestigationState
* Workflow metadata
* Validation tracking

### Workflow Retrieval

* BM25 Retrieval

### Retrieval Evaluation

* Exact Match Retrieval
* Keyword Overlap Retrieval
* Embedding Retrieval
* Hybrid Retrieval

### Evaluation

* Recall@K
* Mean Reciprocal Rank (MRR)

### Agents

* Investigation Agent
* Recommendation Agent

### Guardrails

* Evidence Guardrail
* Confidence Guardrail

### Interfaces

* FastAPI
* Gradio

---

# Learning Outcomes

This project was designed to deepen practical understanding of:

* Agentic AI
* LangGraph
* Retrieval Systems
* Workflow Orchestration
* State Management
* Human-in-the-Loop Design
* Responsible AI
* Enterprise AI Architecture

---

# Future Enhancements

Potential future improvements include:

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

## Retrieval

* Metadata filtering
* Reranking models
* Vector databases

---

## Governance

* Approval workflows
* Audit dashboards
* Reviewer interfaces

---

## Advanced Reasoning

* Risk Assessment Agent
* Change Impact Analysis Agent
* Incident Prioritization Agent

---

# Enterprise Considerations

The current implementation uses local files to simulate enterprise operational systems.

The architecture intentionally separates workflow logic from data-access implementations.

This allows enterprise systems such as:

* Splunk
* Datadog
* ServiceNow
* Elasticsearch
* Confluence

to be integrated in the future without changing workflow orchestration logic.

---

# Disclaimer

This repository is a learning and portfolio project intended to demonstrate enterprise AI architecture, retrieval systems, workflow orchestration, and responsible AI concepts.

It is not intended for production use without additional security, governance, observability, scalability, and operational controls.
