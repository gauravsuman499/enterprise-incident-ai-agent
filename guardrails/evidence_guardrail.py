from models.investigation_state import (
    InvestigationState,
)


def evidence_guardrail(
    state: InvestigationState,
) -> InvestigationState:

    validation_errors = []

    if len(state.log_findings) == 0:

        validation_errors.append(
            "No log evidence found."
        )

    if len(state.metric_findings) == 0:

        validation_errors.append(
            "No metric evidence found."
        )

    if (
        len(
            state.historical_incident_findings
        )
        == 0
    ):

        validation_errors.append(
            "No historical incidents retrieved."
        )

    if validation_errors:

        state.evidence_validation_status = (
            False
        )

        state.evidence_validation_notes = (
            " | ".join(
                validation_errors
            )
        )

    else:

        state.evidence_validation_status = (
            True
        )

        state.evidence_validation_notes = (
            "Evidence validation passed."
        )

    print(
        "\n=== EVIDENCE GUARDRAIL ==="
    )

    print(
        "Logs:",
        len(state.log_findings)
    )

    print(
        "Metrics:",
        len(state.metric_findings)
    )

    print(
        "Historical Incidents:",
        len(
            state.historical_incident_findings
        )
    )

    print(
        "Validation:",
        state.evidence_validation_notes
    )

    return state