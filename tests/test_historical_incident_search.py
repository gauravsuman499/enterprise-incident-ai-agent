from tools.historical_incident_search import (
    search_historical_incidents,
)


def main():

    results = (
        search_historical_incidents(
            "connection pool"
        )
    )

    print("\nRESULTS\n")

    for result in results:
        print(result)
        print("-" * 50)


if __name__ == "__main__":
    main()