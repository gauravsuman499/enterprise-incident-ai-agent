from workflows.end_to_end_workflow import (
    run_end_to_end_workflow,
)


def main():

    result = run_end_to_end_workflow()

    state = result["state"]

    print("\nROOT CAUSE")
    print("------------------")
    print(state.root_cause_hypothesis)

    print("\nCONFIDENCE")
    print("------------------")
    print(state.confidence_score)

    print("\nRECOMMENDATIONS")
    print("------------------")

    for recommendation in state.recommendations:
        print("-", recommendation)

    print("\nLLM REPORT")
    print("------------------")
    print(result["llm_report"])


if __name__ == "__main__":
    main()