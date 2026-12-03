from models.investigation_state import (
    InvestigationState,
)


def evidence_guardrail(
    state: InvestigationState,
) -> InvestigationState:
    """
    Validate that the inferred
    root cause is supported by
    retrieved evidence.
    """

    root_cause = (
        state.root_cause_hypothesis.lower()
    )

    evidence_text = (
        state.incident_description
        + " "
        + " ".join(
            state.log_findings
        )
        + " "
        + state.investigation_summary
    ).lower()

    supported = False

    keywords = root_cause.split()

    for keyword in keywords:

        if keyword in evidence_text:

            supported = True
            break

    state.validation_status = (
        supported
    )

    if supported:

        state.validation_notes = (
            "Evidence validation passed."
        )

    else:

        state.validation_notes = (
            "Root cause not supported "
            "by available evidence."
        )

    return state