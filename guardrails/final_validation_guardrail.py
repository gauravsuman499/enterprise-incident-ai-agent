from models.investigation_state import (
    InvestigationState,
)


def final_validation_guardrail(
    state: InvestigationState,
) -> InvestigationState:

    state.validation_status = (

        state.evidence_validation_status

        and

        state.confidence_validation_status

    )

    state.validation_notes = (

        f"Evidence: "
        f"{state.evidence_validation_notes}"

        +

        " | "

        +

        f"Confidence: "
        f"{state.confidence_validation_notes}"
    )

    print(
        "\n=== FINAL VALIDATION ==="
    )

    print(
        "Overall Status:",
        state.validation_status
    )

    print(
        state.validation_notes
    )

    return state