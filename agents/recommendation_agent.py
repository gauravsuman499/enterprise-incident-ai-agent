from models.investigation_state import InvestigationState


def generate_recommendations(
    state: InvestigationState,
) -> InvestigationState:
    """
    Generate remediation recommendations
    based on root cause hypothesis.
    """

    root_cause = state.root_cause_hypothesis.lower()

    recommendations = []
    rationale = ""

    # --------------------------------------------------
    # Deployment Issues
    # --------------------------------------------------

    if "deployment" in root_cause:

        recommendations = [
            "Review recent deployment changes",
            "Rollback deployment if necessary",
            "Validate application configuration",
            "Verify connection pool settings",
        ]

        rationale = (
            "The investigation suggests the "
            "incident may have been introduced "
            "during a recent deployment."
        )

    # --------------------------------------------------
    # Connection Pool Issues
    # --------------------------------------------------

    elif "connection pool" in root_cause:

        recommendations = [
            "Increase connection pool size",
            "Restart authentication service",
            "Verify database health",
        ]

        rationale = (
            "Connection pool exhaustion can "
            "prevent new database connections "
            "from being established."
        )

    # --------------------------------------------------
    # Database Issues
    # --------------------------------------------------

    elif "database" in root_cause:

        recommendations = [
            "Verify database availability",
            "Check network connectivity",
            "Review recent database changes",
        ]

        rationale = (
            "Database timeout errors suggest "
            "connectivity or availability issues."
        )

    # --------------------------------------------------
    # Fallback
    # --------------------------------------------------

    else:

        recommendations = [
            "Escalate incident for manual review"
        ]

        rationale = (
            "Insufficient evidence to generate "
            "specific recommendations."
        )

    state.recommendations = recommendations
    state.recommendation_rationale = rationale

    return state