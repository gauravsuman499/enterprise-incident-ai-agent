from models.investigation_state import (
    InvestigationState,
)


def confidence_guardrail(
    state: InvestigationState,
) -> InvestigationState:
    """
    Validate confidence score
    produced by investigation.
    """

    threshold = 0.70

    if (
        state.confidence_score
        < threshold
    ):

        state.validation_status = True

        state.validation_notes = (
            f"Low confidence "
            f"({state.confidence_score:.2f}). "
            f"Manual review required."
        )

    else:

        state.validation_status = False

        state.validation_notes = (
            "Confidence validation passed."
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
        state.validation_notes
    )

    return state