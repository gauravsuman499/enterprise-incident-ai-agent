from models.investigation_state import (
    InvestigationState,
)


def confidence_guardrail(
    state: InvestigationState,
) -> InvestigationState:

    threshold = 0.70

    if (
        state.confidence_score
        < threshold
    ):

        state.confidence_validation_status = (
            False
        )

        state.confidence_validation_notes = (
            f"Low confidence "
            f"({state.confidence_score:.2f}). "
            f"Manual review required."
        )

    else:

        state.confidence_validation_status = (
            True
        )

        state.confidence_validation_notes = (
            "Confidence validation passed."
        )

    # ----------------------------------------
    # Overall Validation Status
    # ----------------------------------------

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
        "\n=== CONFIDENCE GUARDRAIL ==="
    )

    print(
        "Confidence:",
        state.confidence_score
    )

    print(
        "Validation Notes:",
        state.confidence_validation_notes
    )

    print(
        "Overall Validation:",
        state.validation_status
    )

    return state