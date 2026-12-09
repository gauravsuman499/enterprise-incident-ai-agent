from workflows.langgraph_workflow import graph

from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)


def main():

    print(
        "\n================================="
    )

    print(
        " INCIDENT INVESTIGATION TEST "
    )

    print(
        "=================================\n"
    )

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    result = graph.invoke(
        state
    )

    # --------------------------------------------------
    # Investigation Results
    # --------------------------------------------------

    print("\nROOT CAUSE")
    print(
        result[
            "root_cause_hypothesis"
        ]
    )

    print("\nCONFIDENCE")
    print(
        result[
            "confidence_score"
        ]
    )

    # --------------------------------------------------
    # Evidence Validation
    # --------------------------------------------------

    print(
        "\nEVIDENCE VALIDATION STATUS"
    )

    print(
        result[
            "evidence_validation_status"
        ]
    )

    print(
        "\nEVIDENCE VALIDATION NOTES"
    )

    print(
        result[
            "evidence_validation_notes"
        ]
    )

    # --------------------------------------------------
    # Confidence Validation
    # --------------------------------------------------

    print(
        "\nCONFIDENCE VALIDATION STATUS"
    )

    print(
        result[
            "confidence_validation_status"
        ]
    )

    print(
        "\nCONFIDENCE VALIDATION NOTES"
    )

    print(
        result[
            "confidence_validation_notes"
        ]
    )

    # --------------------------------------------------
    # Overall Validation
    # --------------------------------------------------

    print(
        "\nOVERALL VALIDATION STATUS"
    )

    print(
        result[
            "validation_status"
        ]
    )

    print(
        "\nOVERALL VALIDATION NOTES"
    )

    print(
        result[
            "validation_notes"
        ]
    )

    # --------------------------------------------------
    # Historical Incidents
    # --------------------------------------------------

    print(
        "\nHISTORICAL INCIDENT COUNT"
    )

    print(
        len(
            result[
                "historical_incident_findings"
            ]
        )
    )

    print(
        "\nHISTORICAL INCIDENT SUMMARY"
    )

    print(
        result[
            "historical_incident_summary"
        ]
    )

    # --------------------------------------------------
    # Recommendations
    # --------------------------------------------------

    print(
        "\nRECOMMENDATION RATIONALE"
    )

    print(
        result[
            "recommendation_rationale"
        ]
    )

    print(
        "\nRECOMMENDATIONS"
    )

    for recommendation in result[
        "recommendations"
    ]:

        print(
            "-",
            recommendation,
        )

    print(
        "\n================================="
    )

    print(
        " WORKFLOW COMPLETED "
    )

    print(
        "=================================\n"
    )


if __name__ == "__main__":
    main()