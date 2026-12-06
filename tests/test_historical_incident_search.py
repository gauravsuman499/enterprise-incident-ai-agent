from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)

from agents.historical_incident_agent import (
    summarize_historical_incidents,
)

from tools.historical_incident_search import (
    search_historical_incidents,
)


def main():

    state = InvestigationState(
        incident_id="TEST-001",
        incident_description="Test Incident",
        incident_severity=IncidentSeverity.P3,
    )

    state.historical_incident_findings = (
        search_historical_incidents(
            "connection pool"
        )
    )

    state = summarize_historical_incidents(
        state
    )

    print("\nSUMMARY\n")

    print(
        state.historical_incident_summary
    )


if __name__ == "__main__":
    main()