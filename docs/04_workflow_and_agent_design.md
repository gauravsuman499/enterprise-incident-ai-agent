# Workflow and Agent Design

## Design Philosophy

The objective of the system is not to maximize the number of agents. Instead, the objective is to decompose the incident investigation workflow into logical responsibilities while keeping the architecture understandable, maintainable, and extensible.

The design follows the principle:

"Use agents only where reasoning is required. Use tools where data retrieval is required."

---

## What Is A Tool?

A tool is a deterministic component that retrieves or processes information.

Examples:

* Read logs
* Retrieve metrics
* Search historical incidents
* Search runbooks

Tools do not perform reasoning. They simply return information.

Example:

read_logs()

returns:

* Error messages
* Exception counts
* Log entries

without making conclusions.

---

## What Is An Agent?

An agent is a reasoning component that interprets information, generates hypotheses, evaluates alternatives, and produces decisions or recommendations.

Agents may use tools but are responsible for reasoning rather than information retrieval.

---

## Agent Responsibilities

### Investigation Agent

Purpose:

Analyze evidence collected from operational systems and generate root cause hypotheses.

Inputs:

* Log findings
* Metric findings
* Historical incidents
* Runbook findings

Outputs:

* Investigation findings
* Root cause hypotheses
* Confidence score

Responsibilities:

* Evidence interpretation
* Pattern recognition
* Hypothesis generation
* Confidence assessment

---

### Decision Support Agent

Purpose:

Generate recommended actions based on investigation findings.

Inputs:

* Investigation findings
* Root cause hypotheses
* Confidence score

Outputs:

* Recommended actions
* Action priorities
* Supporting rationale

Responsibilities:

* Recommendation generation
* Action prioritization
* Decision support

---

## Investigation Workflow

Step 1

Incident is submitted to the system.

Step 2

Guardrail checks validate and sanitize inputs.

Step 3

Workflow state is initialized.

Step 4

Operational tools gather evidence.

* Logs
* Metrics
* Historical incidents
* Runbooks

Step 5

Evidence is aggregated into a shared investigation context.

Step 6

Investigation Agent analyzes evidence and generates root cause hypotheses.

Step 7

Decision Support Agent generates recommendations.

Step 8

Validation checks verify recommendations and confidence levels.

Step 9

Human review is performed.

Step 10

Final investigation report is generated.

---

## Why LangGraph?

The workflow requires:

* Shared state management
* Multi-step execution
* Human approval checkpoints
* Future workflow extensibility

LangGraph provides explicit workflow orchestration and state management capabilities that align well with investigation workflows.

---

## Future Evolution

Future versions may introduce additional reasoning agents if new responsibilities emerge, such as:

* Incident Prioritization Agent
* Change Impact Analysis Agent
* Risk Assessment Agent

However, additional agents should only be introduced when they provide clear architectural value rather than increasing complexity without measurable benefit.