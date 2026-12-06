from evaluation.test_cases import (
    TEST_CASES,
)

from evaluation.retrieval_evaluator import (
    recall_at_k,
    reciprocal_rank,
)

from retrievers.exact_match_retriever import (
    ExactMatchRetriever,
)

from retrievers.keyword_overlap_retriever import (
    KeywordOverlapRetriever,
)

from retrievers.bm25_retriever import (
    BM25Retriever,
)

from retrievers.embedding_retriever import (
    EmbeddingRetriever,
)

from retrievers.hybrid_retriever import (
    HybridRetriever,
)

from tools.historical_incident_search import (
    load_historical_incidents,
)


def evaluate_retriever(
    retriever,
    name,
    incidents,
):

    total_recall = 0
    total_mrr = 0

    print(f"\n===== {name} =====\n")

    for test_case in TEST_CASES:

        query = test_case["query"]

        expected = (
            test_case[
                "expected_incident"
            ]
        )

        results = retriever.retrieve(
            query,
            incidents,
        )

        recall = recall_at_k(
            results,
            expected,
            k=3,
        )

        mrr = reciprocal_rank(
            results,
            expected,
        )

        total_recall += recall
        total_mrr += mrr

        print(
            f"Query: {query}"
        )

        print(
            f"Expected: {expected}"
        )

        print(
            f"Recall@3: {recall}"
        )

        print(
            f"MRR: {mrr:.2f}"
        )

        print("-" * 40)

    avg_recall = (
        total_recall /
        len(TEST_CASES)
    )

    avg_mrr = (
        total_mrr /
        len(TEST_CASES)
    )

    print(
        f"\n{name} RESULTS"
    )

    print(
        f"Average Recall@3: "
        f"{avg_recall:.2f}"
    )

    print(
        f"Average MRR: "
        f"{avg_mrr:.2f}"
    )


def main():

    incidents = (
        load_historical_incidents()
    )

    evaluate_retriever(
        ExactMatchRetriever(),
        "EXACT MATCH",
        incidents,
    )

    evaluate_retriever(
        KeywordOverlapRetriever(),
        "KEYWORD OVERLAP",
        incidents,
    )

    evaluate_retriever(
        BM25Retriever(),
        "BM25",
        incidents,
    )


    evaluate_retriever(
        EmbeddingRetriever(),
        "EMBEDDINGS",
        incidents,
    )

    evaluate_retriever(
        HybridRetriever(),
        "HYBRID",
        incidents,
    )

if __name__ == "__main__":
    main()