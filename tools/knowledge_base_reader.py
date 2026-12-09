from pathlib import Path


def get_knowledge_article(
    root_cause: str,
) -> str:
    """
    Retrieve knowledge article
    for a given root cause.
    """

    mapping = {
        "Connection pool exhaustion":
            "connection_pool_exhaustion.txt",

        "Database connectivity issue":
            "database_connectivity_issue.txt",
    }

    file_name = mapping.get(root_cause)

    if not file_name:
        return "No knowledge article found."

    file_path = (
        Path("data")
        / "knowledge_base"
        / file_name
    )

    return file_path.read_text()