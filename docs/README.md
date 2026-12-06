# Enterprise AI Incident Investigation Copilot

## Overview

Large enterprises operate hundreds of business-critical applications and services. When production incidents occur, engineers often spend significant time gathering information from logs, metrics, historical incidents, operational runbooks, and incident management systems before they can identify likely root causes and determine remediation actions.

This project explores how an AI-powered Incident Investigation Copilot can assist engineers throughout the investigation lifecycle by automating evidence gathering, investigation reasoning, recommendation generation, and human-reviewed decision support.

The solution is intentionally designed as a workflow-oriented agentic AI system that combines:

* Tool Calling
* Retrieval-Augmented Generation (RAG)
* Workflow Orchestration
* Shared State Management
* Human-in-the-Loop Decision Making
* Basic AI Guardrails

The objective is not to automate operational decisions but to accelerate investigation workflows while keeping humans responsible for final actions.

---

## Why This Project?

Many AI projects focus on chatbots and generic question-answering systems.

This project focuses on a realistic enterprise operational problem:

> How can AI assist engineers during incident investigations without removing human oversight?

The goal is to demonstrate practical AI engineering concepts including workflow design, tool integration, reasoning systems, state management, and enterprise architecture.

---

## Business Problem

A typical production incident investigation requires engineers to:

1. Review incident details.
2. Search application and infrastructure logs.
3. Analyze operational metrics.
4. Review historical incidents.
5. Search operational runbooks.
6. Correlate findings across multiple systems.
7. Generate root cause hypotheses.
8. Determine potential remediation actions.

These activities are often performed manually across multiple disconnected tools, leading to:

* Increased Mean Time To Resolution (MTTR)
* Investigation inconsistency
* Operational inefficiencies
* Dependence on tribal knowledge
* Slow onboarding of new engineers

---

## Architecture Decisions

Several alternative approaches were evaluated before selecting the final architecture.

### Alternatives Considered

* Manual investigation workflows
* Rule-based automation
* Classification-based triage systems
* RAG-only assistants
* Single-agent systems

### Why Not Classification?

Classification can categorize incidents but cannot perform investigation, evidence correlation, root cause analysis, or recommendation generation.

### Why Not RAG Alone?

RAG is useful for retrieving runbooks and historical knowledge but cannot independently analyze operational signals such as logs and metrics.

### Why Tools Instead of More Agents?

Data retrieval activities such as log access, metric retrieval, and runbook search are deterministic operations and were implemented as tools rather than agents.

### Why Only Two Agents?

The architecture intentionally limits reasoning responsibilities to:

* Investigation Agent
* Decision Support Agent

This reduces orchestration complexity while maintaining clear separation of responsibilities.

### Why Human-in-the-Loop?

Production remediation actions can impact business-critical systems. Final operational decisions remain under human control to improve safety, governance, and accountability.

---

## High-Level Architecture

```text
Incident Intake
        ↓

Guardrail Layer
        ↓

Investigation State
        ↓

Orchestrator (LangGraph)
        ↓

Tools Layer
  • Log Reader
  • Metrics Reader
  • Historical Incident Search
  • Runbook Search (RAG)

        ↓

Investigation Agent
        ↓

Decision Support Agent
        ↓

Validation Layer
        ↓

Human Review
        ↓

Final Investigation Report
```

Detailed architecture documentation is available in the `docs/` directory.

---

## Core Concepts Demonstrated

### Agentic AI

Specialized reasoning components with clearly defined responsibilities.

### Workflow Orchestration

Multi-step investigation workflows coordinated using LangGraph.

### Shared State Management

Investigation context is maintained throughout workflow execution.

### Tool Calling

Agents interact with operational data sources through tools.

### Retrieval-Augmented Generation (RAG)

Runbooks and historical knowledge are retrieved to support investigations.

### Human-in-the-Loop Systems

Recommendations require human review before operational decisions are made.

### AI Guardrails

Basic safety and validation mechanisms are incorporated into the workflow.

---

## Technology Stack

### AI & Orchestration

* LangGraph
* Ollama
* Qwen 3 / Llama 3.1

### Retrieval

* FAISS
* Sentence Transformers

### Backend

* FastAPI

### User Interface

* Gradio

### Development

* Python
* Git
* GitHub

---

## Repository Structure

```text
enterprise-ai-incident-agent/

├── docs/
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
└── README.md
```

---

## Current Status

### Completed

* Business problem definition
* Solution evaluation
* Architecture design
* Workflow design
* State model design
* Repository design
* V1 scope definition

### In Progress

* Investigation state model
* Tool layer implementation
* LangGraph workflow
* Agent implementation

---

## Learning Objectives

This project is intended to deepen understanding of:

* Agentic AI
* Workflow orchestration
* Tool calling
* LangGraph
* RAG systems
* State management
* Human-in-the-loop systems
* Enterprise AI architecture

---

## Future Enhancements

* Evaluation framework
* Benchmark datasets
* Workflow observability
* Audit dashboards
* Enterprise integrations
* Additional reasoning agents
* Risk assessment capabilities

---

## Enterprise Considerations

The V1 implementation uses local files to simulate operational systems.

The architecture intentionally separates data access behind tool interfaces to allow future replacement with enterprise integrations such as:

- Splunk
- Datadog
- ServiceNow
- Confluence
- Elasticsearch

This enables the workflow and agent layers to remain unchanged as data sources evolve.

## Disclaimer

This repository is a learning and portfolio project intended to demonstrate enterprise AI architecture and agentic workflow concepts. It is not intended for production use without additional security, governance, observability, and operational controls.