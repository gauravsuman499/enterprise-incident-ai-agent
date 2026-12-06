from models.investigation_state import InvestigationState


def investigate(
    state: InvestigationState,
) -> InvestigationState:
    """
    Analyze collected evidence and generate
    a root cause hypothesis.
    """

    log_text = " ".join(state.log_findings)

    root_cause = "Unknown"

    confidence = 0.3

    if "Connection pool exhausted" in log_text:
        root_cause = "Connection pool exhaustion"

        confidence = 0.90

    elif "Database connection timeout" in log_text:
        root_cause = "Database connectivity issue"

        confidence = 0.80

    state.root_cause_hypothesis = root_cause

    state.confidence_score = confidence

    return state