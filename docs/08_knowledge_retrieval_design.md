# Knowledge Retrieval Design

## Why Knowledge Retrieval Matters

Enterprise incident investigations depend heavily on organizational knowledge.

Examples include:

* Historical incidents
* Operational runbooks
* Knowledge base articles
* Troubleshooting procedures
* Remediation playbooks

Hardcoding recommendations directly into application logic creates several problems:

* Difficult maintenance
* Poor scalability
* Knowledge duplication
* Frequent code changes
* Reduced adaptability

For these reasons, the project separates reasoning from knowledge retrieval.

---

# Design Philosophy

The retrieval layer is responsible for providing relevant operational context to the investigation workflow.

The investigation agent focuses on reasoning.

The retrieval layer focuses on finding relevant evidence.

This separation aligns with the principle:

> Use retrieval for knowledge access.
>
> Use agents for reasoning.

---

# Retrieval Objectives

The retrieval system must:

1. Retrieve similar historical incidents.
2. Retrieve operational knowledge.
3. Support explainable investigations.
4. Support recommendation generation and rationale creation.
5. Enable future Retrieval-Augmented Generation (RAG).

---

# Retrieval Evolution

The retrieval architecture evolved incrementally throughout the project.

---

## Phase 1: Exact Match Retrieval

Initial implementation used direct text matching.

Example:

```text id="8v6n7k"
"database timeout"
```

matched only incidents containing the same phrase.

### Benefits

* Very simple
* Highly explainable

### Limitations

* Poor recall
* Sensitive to wording changes
* Misses semantically related incidents

---

## Phase 2: Keyword Overlap Retrieval

The next iteration ranked incidents using keyword overlap.

Example:

```text id="y8kw6x"
database timeout
connection failure
authentication timeout
```

Documents containing more overlapping terms received higher rankings.

### Benefits

* Better recall
* Easy to implement

### Limitations

* No semantic understanding
* Ranking quality remains limited

---

## Phase 3: BM25 Retrieval

BM25 was introduced to improve ranking quality.

BM25 is one of the most widely used retrieval algorithms in enterprise search systems.

### Benefits

* Better ranking quality
* Handles term frequency
* Handles document length normalization
* Strong lexical retrieval performance

### Current Implementation

Implemented using:

```text id="0hhzcm"
rank-bm25
```

---

## Phase 4: Embedding Retrieval

Embedding retrieval was introduced to support semantic matching.

Rather than matching words directly, embeddings compare meaning.

Example:

```text id="l9vkn7"
connection pool exhaustion
```

can retrieve incidents containing:

```text id="izn4gs"
database connection saturation
```

even when wording differs.

### Benefits

* Semantic understanding
* Handles vocabulary mismatch
* Improved recall

---

## Phase 5: Hybrid Retrieval Evaluation

Hybrid retrieval was explored as part of the retrieval benchmarking framework.

The evaluated approach combines:

* BM25 Retrieval
* Embedding Retrieval

Hybrid retrieval leverages the strengths of both approaches.

### Why Hybrid Retrieval?

BM25 is strong at:

* Exact operational terminology
* Error codes
* Log messages

Embeddings are strong at:

* Semantic similarity
* Concept matching
* Vocabulary variation

Combining both can provide:

* Better recall
* Better ranking quality
* Better robustness

### Current Status

Hybrid retrieval is currently evaluated as part of the retrieval benchmarking framework.

The production workflow currently uses BM25 retrieval for historical incident search.

---

# Current Retrieval Architecture

The current workflow uses BM25 retrieval to identify similar historical incidents.

```text
Historical Incidents
        │
        ▼

 ┌───────────────┐
 │ BM25 Retriever│
 └───────┬───────┘
         │
         ▼

 Top Ranked Incidents
         │
         ▼

 Investigation Workflow
```

The retrieved incidents are added to the shared investigation state and used by the Investigation Agent during root cause analysis.

Additional retrieval approaches are evaluated independently through the retrieval benchmarking framework.

---

# Retrieval Evaluation Framework

A retrieval system should be measured rather than assumed to be effective.

To support objective evaluation, the project includes a retrieval benchmarking framework.

---

## Recall@K

Measures whether relevant incidents are retrieved.

Example:

```text id="6c3we4"
Recall@3
```

Measures whether the correct incident appears in the top 3 results.

---

## Mean Reciprocal Rank (MRR)

Measures ranking quality.

A retrieval system receives a higher score when the correct incident appears near the top of the results.

---

## Retrieval Benchmarking

The framework enables comparison across:

* Exact Match Retrieval
* Keyword Overlap Retrieval
* BM25 Retrieval
* Embedding Retrieval
* Hybrid Retrieval

This allows retrieval decisions to be driven by evidence rather than intuition.

---

# Knowledge Base Retrieval

The project also includes knowledge retrieval for recommendation support.

Current implementation uses a lightweight keyword-based knowledge base search.

The retrieval process is executed after investigation and confidence validation.

Retrieved content is stored within the investigation state and supports:

* Recommendation rationale
* Operational context
* Recommendation explainability

Future versions may replace keyword search with semantic retrieval and Retrieval-Augmented Generation (RAG).

---

# Why Retrieval Before Recommendations?

Recommendations should be grounded in evidence.

Without retrieval:

```text id="u7mg1f"
LLM
    ↓
Recommendation
```

recommendations may rely solely on model knowledge.

With retrieval:

```text id="5wk6p2"
Historical Incidents
+
Knowledge Base
+
Investigation Findings
        ↓
Recommendation Agent
```

recommendations become more explainable and auditable.

---

# Enterprise Evolution Path

The architecture intentionally separates retrieval interfaces from implementation details.

This allows future migration to enterprise platforms.

Potential future integrations include:

* OpenSearch
* Elasticsearch
* FAISS
* Pinecone
* Weaviate

Future retrieval architectures may support:

* Hybrid retrieval
* Metadata filtering
* Vector search
* Retrieval-Augmented Generation (RAG)

without requiring changes to workflow orchestration.

---

# Metadata-Aware Retrieval

Future implementations may introduce metadata filtering.

Examples:

* Incident Severity
* Application Name
* Environment
* Region
* Service Owner

Benefits include:

* Improved retrieval precision
* Better scalability
* Enterprise search capabilities

---

# Future Enhancements

Potential future retrieval enhancements include:

## Vector Search

Using enterprise vector databases.

Examples:

* FAISS
* Pinecone
* OpenSearch Vector Search

---

## Reranking Models

Improve ranking quality after retrieval.

Examples:

* Cross Encoders
* LLM-based Reranking

---

## Retrieval-Augmented Generation (RAG)

Use retrieved knowledge directly during reasoning.

Benefits:

* Reduced hallucination
* Better grounding
* More reliable recommendations

---

# Key Design Principle

The retrieval layer is treated as an independent capability that can be evaluated, improved, and scaled without modifying the investigation workflow.

This separation enables continuous improvement of retrieval quality while preserving workflow stability.
