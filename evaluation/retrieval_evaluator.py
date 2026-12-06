def recall_at_k(
    retrieved_incidents,
    expected_incident,
    k=3,
):

    top_k = retrieved_incidents[:k]

    for incident in top_k:

        if expected_incident in incident:
            return 1

    return 0


def reciprocal_rank(
    retrieved_incidents,
    expected_incident,
):

    for rank, incident in enumerate(
        retrieved_incidents,
        start=1,
    ):

        if expected_incident in incident:

            return 1 / rank

    return 0