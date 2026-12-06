from tools.knowledge_base_search import (
    search_knowledge_base,
)


def main():

    article = search_knowledge_base(
        "connection pool exhaustion"
    )

    print("\nKnowledge Article\n")

    print(article)


if __name__ == "__main__":
    main()