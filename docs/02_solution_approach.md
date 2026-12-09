# Solution Approach

## Objective

Provide an AI-powered Incident Investigation Copilot that assists engineers in gathering evidence, correlating information across systems, identifying likely root causes, and generating investigation recommendations.

The solution is intended to augment human investigators rather than replace them.

The primary goal is to reduce investigation effort and Mean Time To Resolution (MTTR) while maintaining human oversight and operational safety.

---

# Design Philosophy

The solution is based on the following principles:

1. Evidence before conclusions
2. Retrieval before recommendations
3. Human oversight over automation
4. Explicit workflow orchestration
5. Explainable investigation outcomes
6. Modular and extensible architecture

The objective is not to build a chatbot.

The objective is to build an investigation workflow that mirrors how enterprise engineers actually investigate incidents.

---

# Alternative Approaches Considered

## Manual Investigation

Current incident investigations require engineers to manually navigate multiple systems, gather evidence, review historical incidents, and search operational runbooks.

### Advantages

* Proven approach
* Human expertise drives decisions
* No additional system complexity

### Limitations

* Time-consuming
* Inconsistent investigation quality
* Highly dependent on experienced personnel
* Increased Mean Time To Resolution (MTTR)

### Decision

Manual investigation remains necessary for final decision-making but does not scale efficiently as system complexity grows.

---

## Rule-Based Automation

Traditional automation can execute predefined workflows such as collecting logs, querying metrics, or triggering notifications.

### Advantages

* Deterministic behavior
* Easy to audit
* Effective for repetitive tasks

### Limitations

* Struggles with contextual reasoning
* Difficult to adapt to new failure patterns
* Limited ability to analyze unstructured information

### Decision

Rule-based automation is useful for evidence collection but cannot independently perform investigation and reasoning tasks.

---

## Classification Models

A machine learning model could classify incidents into predefined categories such as:

* Authentication Failure
* Database Issue
* Network Failure
* Application Error

### Advantages

* Fast inference
* Easy evaluation
* Useful for triage workflows

### Limitations

* Does not explain why the incident occurred
* Does not gather evidence
* Does not retrieve historical context
* Does not recommend remediation actions

### Decision

Classification may assist triage but does not solve the broader investigation workflow.

---

## Retrieval-Augmented Generation (RAG)

A RAG-based assistant could retrieve relevant runbooks, knowledge articles, and historical incidents.

### Advantages

* Strong knowledge retrieval
* Reduces documentation search effort
* Provides contextual information

### Limitations

* Does not analyze logs
* Does not analyze metrics
* Cannot independently correlate operational signals
* Does not generate evidence-based investigation hypotheses

### Decision

RAG is an important capability within the solution but is not sufficient by itself.

---

## Single AI Investigator

A single AI system could be provided with access to logs, metrics, runbooks, and historical incidents.

### Advantages

* Simpler architecture
* Lower operational complexity
* Easier implementation

### Limitations

* Difficult to isolate responsibilities
* Harder to evaluate reasoning steps
* Reduced transparency of the investigation process
* Less extensible as new data sources are added

### Decision

Investigation workflows are naturally composed of multiple specialized activities. Separating responsibilities improves maintainability, transparency, and future extensibility.

---

## Workflow-Oriented AI Systems

A workflow-oriented AI system decomposes the investigation process into multiple coordinated stages such as evidence collection, retrieval, validation, investigation, and recommendation generation.

### Advantages

* Clear separation of responsibilities
* Better observability
* Easier debugging
* Supports governance checkpoints
* Enables human review routing
* More suitable for enterprise operational workflows

### Limitations

* More components to manage
* Higher implementation complexity
* Requires workflow orchestration

### Decision

Incident investigations are naturally multi-step processes.

A workflow-oriented architecture provides greater transparency, governance, and extensibility than a single reasoning component.

This approach ultimately became the foundation of the solution.

---

# Retrieval Strategy Evaluation

Historical incident retrieval is a critical dependency for investigation quality.

Rather than assuming a retrieval approach is effective, the project evaluates multiple retrieval strategies.

Implemented retrieval approaches include:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* BM25 Retrieval
* Embedding Retrieval
* Hybrid Retrieval

The objective is to identify which retrieval strategy provides the best investigation context.

### Evaluation Metrics

Retrieval quality is measured using:

* Recall@K
* Mean Reciprocal Rank (MRR)

This enables retrieval decisions to be driven by measurable performance rather than intuition.

---

# Proposed Solution

The proposed solution is an AI-powered Incident Investigation Copilot that combines evidence gathering, retrieval, correlation, investigation reasoning, validation, and recommendation generation into a structured workflow.

The system:

* Collects evidence from multiple operational sources
* Analyzes logs and metrics
* Retrieves relevant historical incidents
* Retrieves operational knowledge
* Correlates findings across systems
* Generates root cause hypotheses
* Produces confidence assessments
* Generates recommendations
* Routes low-confidence investigations for human review

---

# Workflow-Oriented Architecture

The solution is implemented as a workflow rather than a single AI interaction.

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

This workflow mirrors how enterprise investigations are typically performed while introducing governance checkpoints and conditional human review routing.

---

# Governance and Safety

Operational investigations may influence actions taken against production systems.

To improve reliability and maintain human oversight, the solution incorporates governance controls.

## Evidence Validation

Verifies that sufficient evidence has been collected before investigation proceeds.

Examples:

* Log evidence available
* Metric evidence available
* Historical incidents retrieved

---

## Confidence Validation

Evaluates confidence produced by the investigation process.

Low-confidence investigations are flagged for additional review.

---

## Human Review Routing

The workflow incorporates conditional human review routing to provide additional oversight when investigation confidence is low.

Human review is triggered when:

* Confidence falls below the configured threshold

Future versions may also trigger human review when:

* Evidence validation fails
* Recommendation quality is uncertain
* Governance policies require manual approval

This approach balances automation efficiency with operational safety and accountability.

---

# Why This Approach Was Selected

The selected approach addresses the primary business challenge of reducing investigation effort and Mean Time To Resolution (MTTR) while maintaining human oversight.

Unlike classification systems, the solution focuses on investigation rather than categorization.

Unlike standalone RAG systems, the solution reasons across multiple operational signals.

Unlike fully automated remediation systems, the solution preserves human control over operational actions.

Unlike a single AI component, the workflow-oriented architecture provides transparency, governance, and extensibility.

The approach balances:

* Automation
* Explainability
* Operational safety
* Governance
* Extensibility

while remaining aligned with real-world enterprise incident response workflows.

---

# Why This Project Uses Agentic AI Instead of a Chatbot

Many AI solutions are implemented as conversational assistants that answer questions based on user input.

Incident investigations require more than question answering.

The system must:

* Gather evidence
* Retrieve historical context
* Maintain investigation state
* Execute validation checks
* Route investigations through governance controls
* Generate structured recommendations

For these reasons, the project adopts an agentic workflow architecture rather than a standalone chatbot architecture.

This approach more closely reflects how enterprise operational systems are designed and governed.

---

# Expected Outcome

The expected outcome is a system that assists engineers throughout the investigation lifecycle by:

* Accelerating evidence gathering
* Improving investigation consistency
* Surfacing relevant historical knowledge
* Supporting root cause analysis
* Generating evidence-based recommendations
* Preserving human oversight

The objective is not autonomous operations.

The objective is to create a trustworthy AI copilot that enhances the effectiveness of human investigators.
