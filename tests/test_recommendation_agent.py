from agents.investigation_agent import (
    investigate,
)
from agents.recommendation_agent import (
    generate_recommendations,
)
from workflows.investigation_workflow import (
    run_investigation_workflow,
)


def main():

    state = run_investigation_workflow()

    state = investigate(state)

    state = generate_recommendations(state)

    print("\nRecommendations\n")

    for recommendation in state.recommendations:
        print(f"- {recommendation}")

    print("\nRationale\n")

    print(state.recommendation_rationale)


if __name__ == "__main__":
    main()