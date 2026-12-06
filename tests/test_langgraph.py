from workflows.langgraph_workflow import graph

from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)


def main():

    print("TEST FILE EXECUTED")

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    print(graph)
    result = graph.invoke(
        state
    )

    print("\nDEBUG RESULT")
    print(type(result))
    print(result)

    print("\nHISTORICAL INCIDENTS")
    print(result["historical_incident_findings"])

    print("\nHISTORICAL SUMMARY")
    print(
        result["historical_incident_summary"]
    )

    print("\nROOT CAUSE RAW")
    print(repr(result["root_cause_hypothesis"]))

    print("\nCONFIDENCE")
    print(result["confidence_score"])

    print("\nRECOMMENDATIONS RAW")
    print(result["recommendations"])

    for recommendation in result["recommendations"]:
        print("-", recommendation)


if __name__ == "__main__":
    main()