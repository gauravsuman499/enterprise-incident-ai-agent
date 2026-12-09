from retrievers.base_retriever import (
    BaseRetriever,
)


class ExactMatchRetriever(
    BaseRetriever
):

    def retrieve(
        self,
        query: str,
        incidents: list[str],
    ) -> list[str]:

        matches = []

        query = query.lower()

        for incident in incidents:

            if query in incident.lower():

                matches.append(
                    incident
                )

        return matches