# Data Model and State Design

## Design Principles

The workflow is designed around explicit state management.

Rather than passing unstructured information between components, all workflow stages interact through a shared investigation state.

Benefits include:

* Improved maintainability
* Easier debugging
* Better observability
* Clear component contracts
* Easier future extensibility

---

## Investigation State

The Investigation State represents all information collected and generated during workflow execution.

### Core Fields

Incident Information

* incident_id
* incident_description
* incident_severity

Evidence Collection

* log_findings
* metric_findings
* historical_incident_findings
* runbook_findings

Investigation Outputs

* root_cause_hypothesis
* confidence_score

Decision Support Outputs

* recommendations
* recommendation_rationale

Validation Outputs

* validation_status
* validation_notes

Workflow Metadata

* investigation_timestamp
* workflow_status

---

## Confidence Score

The system exposes confidence rather than presenting conclusions as absolute facts.

Confidence values range from:

0.0 to 1.0

Examples:

* 0.90 = High Confidence
* 0.70 = Medium Confidence
* 0.40 = Low Confidence

Low-confidence investigations may require additional human review.

---

## Investigation Findings

Each investigation stage produces structured findings.

Example:

Finding

* source
* summary
* supporting_evidence

Examples of sources:

* Logs
* Metrics
* Historical Incidents
* Runbooks

This structure improves explainability and auditability.

---

## Final Investigation Report

The workflow produces a structured investigation report.

Contents include:

### Incident Summary

* Incident ID
* Description
* Severity

### Evidence Summary

* Log Findings
* Metric Findings
* Historical Findings
* Runbook Findings

### Investigation Results

* Root Cause Hypothesis
* Confidence Score

### Decision Support

* Recommended Actions
* Recommendation Rationale

### Validation Results

* Validation Status
* Validation Notes

### Human Review

* Approval Status
* Reviewer Comments

---

## Why Shared State?

The workflow requires multiple components to contribute findings to a common investigation context.

Shared state enables:

* Consistent information flow
* Easier orchestration
* Human approval checkpoints
* Future workflow branching

This design aligns naturally with workflow orchestration frameworks such as LangGraph.