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

    result = graph.invoke(
        state
    )

    print("\nFULL RESULT KEYS")
    print(result.keys())

    print("\nDEBUG RESULT")
    print(type(result))

    print("\nHISTORICAL INCIDENTS")
    print(
        result[
            "historical_incident_findings"
        ]
    )

    print("\nHISTORICAL SUMMARY")
    print(
        result[
            "historical_incident_summary"
        ]
    )

    print("\nROOT CAUSE RAW")
    print(
        repr(
            result[
                "root_cause_hypothesis"
            ]
        )
    )

    print("\nCONFIDENCE")
    print(
        result[
            "confidence_score"
        ]
    )

    print("\nVALIDATION STATUS")
    print(
        result[
            "validation_status"
        ]
    )

    print("\nVALIDATION NOTES")
    print(
        result[
            "validation_notes"
        ]
    )

    print("\nRECOMMENDATION RATIONALE")
    print(
        result[
            "recommendation_rationale"
        ]
    )

    print("\nRECOMMENDATIONS RAW")
    print(
        result[
            "recommendations"
        ]
    )

    print("\nRECOMMENDATIONS")

    for recommendation in result[
        "recommendations"
    ]:

        print(
            "-",
            recommendation,
        )


if __name__ == "__main__":
    main()