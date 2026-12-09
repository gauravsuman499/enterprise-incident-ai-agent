from models.investigation_state import (
    InvestigationState,
)


def summarize_historical_incidents(
    state: InvestigationState,
) -> InvestigationState:
    """
    Creates a concise summary of
    retrieved historical incidents.
    """

    if not state.historical_incident_findings:

        state.historical_incident_summary = (
            "No similar historical incidents found."
        )

        return state

    summaries = []

    for incident in (
        state.historical_incident_findings
    ):

        lines = incident.splitlines()

        incident_id = "Unknown"
        root_cause = "Unknown"
        resolution = "Unknown"

        for i, line in enumerate(lines):

            line = line.strip()

            if line.startswith("Incident ID"):
                incident_id = line

            elif line.startswith("Root Cause"):

                if i + 1 < len(lines):
                    root_cause = lines[i + 1].strip()

            elif line.startswith("Resolution"):

                if i + 1 < len(lines):
                    resolution = lines[i + 1].strip()

        summaries.append(
            f"""
{incident_id}

Root Cause:
{root_cause}

Resolution:
{resolution}
"""
        )

    state.historical_incident_summary = (
        "\n".join(summaries)
    )

    return state