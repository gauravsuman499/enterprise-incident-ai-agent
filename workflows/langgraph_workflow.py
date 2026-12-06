from models.investigation_state import InvestigationState


class InvestigationGraph:
    def invoke(self, state: InvestigationState) -> dict[str, object]:
        incident_id = state.incident_id.strip()
        if not incident_id:
            raise ValueError("incident_id must not be empty")
        return {
            "incident_id": incident_id,
            "root_cause_hypothesis": (
                f"Insufficient diagnostic data for incident {incident_id}; "
                "a service or dependency health check is the leading hypothesis."
            ),
            "confidence_score": 0.25,
            "recommendations": [
                "Collect application, infrastructure, and dependency logs for the incident window.",
                "Check recent deployments and configuration changes.",
                "Validate service health, saturation, and error-rate metrics.",
            ],
        }


graph = InvestigationGraph()
