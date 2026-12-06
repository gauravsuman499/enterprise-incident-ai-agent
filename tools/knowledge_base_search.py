from pathlib import Path


def search_knowledge_base(
    query: str,
) -> str:
    """
    Simple keyword search over the knowledge base.
    Returns the most relevant article.
    """

    knowledge_base_path = Path(
        "data/knowledge_base"
    )

    query = query.lower()

    best_match = None

    for file_path in knowledge_base_path.glob("*.txt"):

        content = file_path.read_text().lower()

        if query in content:
            best_match = file_path.read_text()
            break

    if best_match:
        return best_match

    return "No relevant knowledge article found."