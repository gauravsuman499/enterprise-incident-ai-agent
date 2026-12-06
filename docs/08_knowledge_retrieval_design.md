# Knowledge Retrieval Design

## Why Not Hardcode Recommendations?

Business knowledge changes frequently and should not be embedded directly into application code.

## Design Decision

Recommendations are retrieved from a knowledge repository using root cause hypotheses generated during investigation.

## Benefits

- Easier maintenance
- Better scalability
- Supports future RAG integration
- Supports enterprise knowledge systems
- Reduces code changes when operational procedures evolve

## Future Enhancements

- Confluence integration
- OpenSearch integration
- Semantic search
- Vector database retrieval
- Hybrid search


## Retrieval Evolution Roadmap

The retrieval layer is intentionally designed to evolve incrementally as the knowledge base grows.

### V1: Keyword Search

Current implementation uses simple keyword matching over local knowledge base documents.

Benefits:

* Simple implementation
* Easy to understand and debug
* No additional infrastructure required
* Suitable for small knowledge repositories

### V2: BM25 Search

As the number of runbooks and incident documents increases, BM25 ranking can improve retrieval quality.

Potential Technologies:

* Elasticsearch
* OpenSearch

Benefits:

* Better relevance ranking
* Fast search performance
* Widely adopted enterprise pattern

### V3: Hybrid Search

Combine keyword search with semantic retrieval.

Benefits:

* Captures exact keyword matches
* Improves retrieval of semantically similar incidents
* Reduces dependence on exact terminology

### V4: Vector Search with Metadata Filtering

Introduce embedding-based retrieval and metadata-aware filtering.

Potential Technologies:

* FAISS
* OpenSearch Vector Search
* Pinecone
* Weaviate

Example Metadata Filters:

* Incident Severity
* Application Name
* Environment
* Region
* Service Owner

Benefits:

* Improved retrieval accuracy
* Better scalability
* Enterprise-grade retrieval architecture
* Foundation for Retrieval-Augmented Generation (RAG)
