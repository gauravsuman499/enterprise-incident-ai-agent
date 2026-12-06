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

## High-Level Architecture

The system consists of the following major components:

1. Incident Intake
2. Guardrail Layer
3. Investigation State
4. Workflow Orchestrator
5. Tools Layer
6. Evidence Correlation Layer
7. Investigation Agent
8. Decision Support Agent
9. Validation Layer
10. Human Review Layer
11. Final Investigation Report

---



## Architecture Diagram
## Architecture Diagram

```text
┌───────────────────────────────────────────┐
│              Incident Intake              │
└─────────────────────┬─────────────────────┘
                      │
                      ▼
┌───────────────────────────────────────────┐
│              Guardrail Layer              │
├───────────────────────────────────────────┤
│ • PII Detection                           │
│ • Prompt Injection Detection              │
│ • Input Validation                        │
└─────────────────────┬─────────────────────┘
                      │
                      ▼
┌───────────────────────────────────────────┐
│           Investigation State             │
├───────────────────────────────────────────┤
│ • Incident Details                        │
│ • Findings                                │
│ • Root Cause Hypotheses                   │
│ • Confidence Scores                       │
│ • Recommendations                         │
└─────────────────────┬─────────────────────┘
                      │
                      ▼
┌───────────────────────────────────────────┐
│         Workflow Orchestrator             │
│              (LangGraph)                  │
└─────────────────────┬─────────────────────┘
                      │
                      ▼

      ┌─────────────────────────────────┐
      │            Tools Layer          │
      ├─────────────────────────────────┤
      │ • Log Reader                    │
      │ • Metrics Reader                │
      │ • Historical Incident Search    │
      │ • Runbook Search (RAG)          │
      └─────────────────────────────────┘
                      │
                      ▼

┌───────────────────────────────────────────┐
│          Investigation Agent              │
├───────────────────────────────────────────┤
│ • Analyze Evidence                        │
│ • Correlate Findings                      │
│ • Generate Root Cause Hypotheses          │
│ • Confidence Assessment                   │
└─────────────────────┬─────────────────────┘
                      │
                      ▼

┌───────────────────────────────────────────┐
│         Decision Support Agent            │
├───────────────────────────────────────────┤
│ • Recommend Actions                       │
│ • Prioritize Next Steps                   │
│ • Explain Reasoning                       │
└─────────────────────┬─────────────────────┘
                      │
                      ▼

┌───────────────────────────────────────────┐
│             Validation Layer              │
├───────────────────────────────────────────┤
│ • Grounding Checks                        │
│ • Confidence Threshold Checks             │
│ • Output Validation                       │
└─────────────────────┬─────────────────────┘
                      │
                      ▼

┌───────────────────────────────────────────┐
│              Human Review                 │
├───────────────────────────────────────────┤
│ • Approve / Reject                        │
│ • Reviewer Comments                       │
└─────────────────────┬─────────────────────┘
                      │
                      ▼

┌───────────────────────────────────────────┐
│       Final Investigation Report          │
├───────────────────────────────────────────┤
│ • Evidence Summary                        │
│ • Root Cause Hypothesis                   │
│ • Confidence Score                        │
│ • Recommended Actions                     │
└───────────────────────────────────────────┘


═══════════════════════════════════════════════
            Cross-Cutting Concerns
═══════════════════════════════════════════════

• Audit Logging
• Observability Hooks
• Evaluation Framework
```


## Component Responsibilities

### Incident Intake

Receives the incident description, incident identifier, or user-provided context that initiates the investigation workflow.

### Guardrail Layer

Performs safety and validation checks before the investigation begins.

Responsibilities include:

* PII detection
* Prompt injection detection
* Input validation

### Investigation State

Maintains shared workflow state throughout the investigation lifecycle.

Examples include:

* Incident details
* Log findings
* Metric findings
* Historical incident findings
* Runbook findings
* Root cause hypotheses
* Confidence scores
* Recommendations

### Workflow Orchestrator

Coordinates workflow execution and manages information flow between components.

Responsibilities include:

* State management
* Workflow routing
* Execution sequencing
* Human approval checkpoints

### Tools Layer

Provides access to operational data sources.

Initial tools include:

* Log Reader
* Metrics Reader
* Historical Incident Search
* Runbook Search

Future enterprise integrations may include:

* Splunk
* Datadog
* ServiceNow
* Confluence
* Elasticsearch

### Evidence Correlation Layer

Combines evidence collected from multiple sources into a unified investigation context.

Responsibilities include:

* Evidence aggregation
* Signal correlation
* Context construction

### Investigation Agent

Analyzes correlated evidence and generates root cause hypotheses.

Responsibilities include:

* Investigation reasoning
* Hypothesis generation
* Confidence assessment

### Decision Support Agent

Generates recommended next actions based on investigation findings.

Responsibilities include:

* Recommendation generation
* Action prioritization
* Explanation generation

### Validation Layer

Validates outputs before presenting them to users.

Responsibilities include:

* Recommendation validation
* Confidence threshold checks
* Grounding verification

### Human Review Layer

Ensures final operational decisions remain under human control.

### Final Investigation Report

Provides a structured summary containing:

* Evidence collected
* Findings
* Root cause hypotheses
* Confidence assessment
* Recommended actions

---

## Cross-Cutting Concerns

### Audit Logging

Records workflow execution and investigation activities for auditability and future analysis.

### Observability

Captures workflow metrics and execution events to support monitoring and troubleshooting.

### Evaluation Framework

Supports ongoing measurement of investigation quality, recommendation quality, and system performance.