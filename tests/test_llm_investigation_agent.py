from agents.llm_investigation_agent import (
    llm_investigate,
)
from models.investigation_state import (
    IncidentSeverity,
    InvestigationState,
)


def main():

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="""
Users are unable to authenticate.
Authentication failures are increasing.
""",
        incident_severity=IncidentSeverity.P1,
    )

    state.log_findings = [
        "ERROR Authentication request failed",
        "ERROR Connection pool exhausted",
        "ERROR Database connection timeout",
    ]

    state.metric_findings = [
        "Current latency: 2400 ms",
        "Error rate: 18%",
        "CPU utilization: 92%",
    ]

    state.runbook_findings = [
        "Restart authentication service",
        "Verify database connectivity",
        "Check connection pool settings",
    ]

    state = llm_investigate(state)

    print("\nROOT CAUSE ANALYSIS\n")
    print(state.investigation_summary)

    print("\nCONFIDENCE\n")
    print(state.confidence_score)


if __name__ == "__main__":
    main()