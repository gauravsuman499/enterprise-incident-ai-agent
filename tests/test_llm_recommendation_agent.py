from agents.llm_recommendation_agent import (
    generate_recommendation_report,
)


def main():

    incident_summary = """
Authentication failures observed after deployment.
Database timeout errors increasing.
Users unable to log in.
"""

    root_cause = (
        "Connection pool exhaustion"
    )

    knowledge_article = """
Connection pool exhaustion occurs when
all database connections are consumed.

Recommended Actions:
- Increase pool size
- Restart service
- Investigate connection leaks
"""

    report = (
        generate_recommendation_report(
            incident_summary,
            root_cause,
            knowledge_article,
        )
    )

    print("\nLLM REPORT\n")
    print(report)


if __name__ == "__main__":
    main()