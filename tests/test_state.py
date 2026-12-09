from models.investigation_state import (
    IncidentSeverity,
    InvestigationState,
)


def main():
    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="Users unable to login after deployment",
        incident_severity=IncidentSeverity.P1,
    )

    print("\nInvestigation State Created Successfully\n")
    print(state.model_dump())


if __name__ == "__main__":
    main()