class BaseRetriever:

    def retrieve(
        self,
        query: str,
        incidents: list[str],
    ) -> list[str]:

        raise NotImplementedError