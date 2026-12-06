from workflows.investigation_workflow import (
    run_investigation_workflow,
)


def main():

    state = run_investigation_workflow()

    print("\nWorkflow Executed Successfully\n")

    print(state.model_dump())


if __name__ == "__main__":
    main()