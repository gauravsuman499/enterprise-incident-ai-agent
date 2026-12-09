from sentence_transformers import (
    SentenceTransformer,
)

from sklearn.metrics.pairwise import (
    cosine_similarity,
)

from retrievers.base_retriever import (
    BaseRetriever,
)


class EmbeddingRetriever(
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

        doc_embeddings = (
            self.model.encode(
                incidents
            )
        )

        query_embedding = (
            self.model.encode(
                [query]
            )
        )

        similarities = (
            cosine_similarity(
                query_embedding,
                doc_embeddings,
            )[0]
        )

        ranked = sorted(
            zip(
                similarities,
                incidents,
            ),
            reverse=True,
        )

        return [
            incident
            for _, incident
            in ranked[:3]
        ]