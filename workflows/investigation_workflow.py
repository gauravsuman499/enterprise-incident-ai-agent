from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
    WorkflowStatus,
)

from tools.incident_reader import read_incident
from tools.log_reader import read_logs
from tools.metrics_reader import read_metrics
from tools.runbook_reader import read_runbook


def run_investigation_workflow() -> InvestigationState:
    """
    Execute evidence collection workflow.
    """

    incident_text = read_incident(
        "data/incidents/incident_1001.txt"
    )

    log_findings = read_logs(
        "data/logs/authentication_service.log"
    )

    metric_findings = read_metrics(
        "data/metrics/authentication_metrics.txt"
    )

    runbook_text = read_runbook(
        "data/runbooks/authentication_timeout_runbook.txt"
    )

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description=incident_text,
        incident_severity=IncidentSeverity.P1,
        log_findings=log_findings,
        metric_findings=metric_findings,
        runbook_findings=[runbook_text],
        workflow_status=WorkflowStatus.INVESTIGATING,
    )

    return state