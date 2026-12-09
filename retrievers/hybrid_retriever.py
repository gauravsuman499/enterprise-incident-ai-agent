from rank_bm25 import BM25Okapi
from sentence_transformers import (
    SentenceTransformer,
    util,
)

from retrievers.base_retriever import (
    BaseRetriever,
)


class HybridRetriever(
    BaseRetriever,
):

    def __init__(self):

        self.model = (
            SentenceTransformer(
                "all-MiniLM-L6-v2"
            )
        )

    def retrieve(
        self,
        query,
        incidents,
    ):

        # -------------------
        # BM25 Scores
        # -------------------

        tokenized_docs = [

            incident.lower().split()

            for incident in incidents

        ]

        bm25 = BM25Okapi(
            tokenized_docs
        )

        bm25_scores = bm25.get_scores(
            query.lower().split()
        )

        # -------------------
        # Embedding Scores
        # -------------------

        query_embedding = (
            self.model.encode(
                query,
                convert_to_tensor=True,
            )
        )

        incident_embeddings = (
            self.model.encode(
                incidents,
                convert_to_tensor=True,
            )
        )

        cosine_scores = (
            util.cos_sim(
                query_embedding,
                incident_embeddings,
            )[0]
            .cpu()
            .numpy()
        )

        # -------------------
        # Normalize BM25
        # -------------------

        max_bm25 = max(
            bm25_scores
        )

        if max_bm25 > 0:

            bm25_scores = [
                score / max_bm25
                for score
                in bm25_scores
            ]

        # -------------------
        # Combine Scores
        # -------------------

        combined = []

        for i, incident in enumerate(
            incidents
        ):

            score = (
                0.5 * bm25_scores[i]
                +
                0.5 * cosine_scores[i]
            )

            combined.append(
                (
                    score,
                    incident,
                )
            )

        combined.sort(
            reverse=True,
            key=lambda x: x[0]
        )

        return [
            incident
            for score, incident
            in combined[:3]
        ]