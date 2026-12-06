from retrievers.base_retriever import (
    BaseRetriever,
)


class KeywordOverlapRetriever(
    BaseRetriever
):

    def retrieve(
        self,
        query: str,
        incidents: list[str],
    ) -> list[str]:

        query_words = set(
            query.lower().split()
        )

        ranked_results = []

        for incident in incidents:

            incident_words = set(
                incident.lower().split()
            )

            overlap = len(
                query_words.intersection(
                    incident_words
                )
            )

            ranked_results.append(
                (
                    overlap,
                    incident,
                )
            )

        ranked_results.sort(
            reverse=True,
            key=lambda x: x[0]
        )

        print(
            "\n=== RETRIEVER SCORES ==="
        )

        for score, _ in ranked_results:

            print(
                "Score:",
                score
            )

        return [
            incident
            for _, incident
            in ranked_results
        ]