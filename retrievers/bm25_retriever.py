from rank_bm25 import BM25Okapi

from retrievers.base_retriever import (
    BaseRetriever,
)


class BM25Retriever(
    BaseRetriever,
):

    def retrieve(
        self,
        query,
        incidents,
    ):

        tokenized_docs = [
            incident.lower().split()
            for incident in incidents
        ]

        bm25 = BM25Okapi(
            tokenized_docs
        )

        scores = bm25.get_scores(
            query.lower().split()
        )

        ranked = sorted(
            zip(
                scores,
                incidents,
            ),
            reverse=True,
        )

        return [
            incident
            for _, incident
            in ranked[:3]
        ]