from models.investigation_state import (
    IncidentSeverity,
    InvestigationState,
)
from workflows.langgraph_workflow import graph


def main():

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    result = graph.invoke(
        state
    )

    print("\nDEBUG RESULT")
    print(type(result))
    print(result)

    print("\nROOT CAUSE RAW")
    print(result["root_cause_hypothesis"])

    print("\nCONFIDENCE")
    print(result["confidence_score"])

    print("\nRECOMMENDATIONS RAW")
    print(result["recommendations"])

    for recommendation in result["recommendations"]:
        print("-", recommendation)


if __name__ == "__main__":
    main()