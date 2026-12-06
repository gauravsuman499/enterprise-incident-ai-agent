from agents.investigation_agent import investigate
from workflows.investigation_workflow import (
    run_investigation_workflow,
)


def main():

    state = run_investigation_workflow()

    updated_state = investigate(state)

    print("\nRoot Cause Analysis\n")

    print(
        f"Root Cause: "
        f"{updated_state.root_cause_hypothesis}"
    )

    print(
        f"Confidence: "
        f"{updated_state.confidence_score}"
    )


if __name__ == "__main__":
    main()