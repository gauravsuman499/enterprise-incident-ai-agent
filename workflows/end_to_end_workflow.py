from agents.investigation_agent import investigate
from agents.llm_recommendation_agent import (
    generate_recommendation_report,
)
from agents.recommendation_agent import (
    generate_recommendations,
)
from tools.incident_reader import read_incident
from tools.knowledge_base_search import (
    search_knowledge_base,
)
from tools.log_reader import read_logs
from tools.metrics_reader import read_metrics
from tools.runbook_reader import read_runbook

from models.investigation_state import (
    IncidentSeverity,
    InvestigationState,
)


def run_end_to_end_workflow():

    state = InvestigationState(
        incident_id="INC-1001",
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    # --------------------------------------------------
    # Collect Evidence
    # --------------------------------------------------

    incident = read_incident(
        "data/incidents/incident_1001.txt"
    )

    logs = read_logs(
        "data/logs/authentication_service.log"
    )

    metrics = read_metrics(
        "data/metrics/authentication_metrics.txt"
    )

    runbook = read_runbook(
        "data/runbooks/authentication_timeout_runbook.txt"
    )

    state.incident_description = incident

    state.log_findings.extend(logs)

    state.metric_findings.append(metrics)

    state.runbook_findings.append(runbook)

    # --------------------------------------------------
    # Investigation Agent
    # --------------------------------------------------

    state = investigate(state)

    # --------------------------------------------------
    # Knowledge Search
    # --------------------------------------------------

    kb_article = search_knowledge_base(
        state.root_cause_hypothesis
    )

    # --------------------------------------------------
    # Recommendation Agent
    # --------------------------------------------------

    state = generate_recommendations(
    state
    )
    
    # --------------------------------------------------
    # LLM Recommendation Agent
    # --------------------------------------------------

    llm_report = generate_recommendation_report(
        incident_summary=incident,
        root_cause=state.root_cause_hypothesis,
        knowledge_article=kb_article,
    )

    return {
        "state": state,
        "llm_report": llm_report,
    }