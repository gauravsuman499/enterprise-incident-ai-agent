from langgraph.graph import StateGraph

from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)

from agents.llm_investigation_agent import (
    llm_investigate,
)


from tools.incident_reader import read_incident
from tools.log_reader import read_logs
from tools.metrics_reader import read_metrics
from tools.runbook_reader import read_runbook

from tools.knowledge_base_search import (
    search_knowledge_base,
)

from tools.historical_incident_search import (
    load_historical_incidents,
)

from agents.recommendation_agent import (
    generate_recommendations,
)


from guardrails.confidence_guardrail import (
    confidence_guardrail,
)

from guardrails.evidence_guardrail import (
    evidence_guardrail,
)

from retrievers.bm25_retriever import (
    BM25Retriever,
)

# --------------------------------------------------
# Evidence Collection Node
# --------------------------------------------------

def collect_evidence_node(
    state: InvestigationState,
):

    incident = read_incident(
        "data/incidents/active/incident_1001.txt"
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

    state.metric_findings.extend(metrics)

    state.runbook_findings.extend(runbook)

    return state


# --------------------------------------------------
# Historical Search Node
# --------------------------------------------------

# --------------------------------------------------
# Historical Search Node
# --------------------------------------------------

def collect_historical_incidents_node(
    state: InvestigationState,
) -> InvestigationState:

    print(
        "\n=== BM25 RETRIEVAL NODE ==="
    )

    incidents = (
        load_historical_incidents()
    )

    retriever = BM25Retriever()

    # ----------------------------------------
    # Build Retrieval Query
    # ----------------------------------------

    search_query_parts = []

    for log in state.log_findings:

        if (
            "Connection pool exhausted"
            in log
        ):
            search_query_parts.append(
                "connection pool exhausted"
            )

        if (
            "Database connection timeout"
            in log
        ):
            search_query_parts.append(
                "database connection timeout"
            )

        if (
            "Authentication request failed"
            in log
        ):
            search_query_parts.append(
                "authentication failure"
            )

    search_query = " ".join(
        search_query_parts
    )

    print(
        "\nRetrieval Query:"
    )

    print(search_query)

    # ----------------------------------------
    # BM25 Retrieval
    # ----------------------------------------

    historical_results = (
        retriever.retrieve(
            search_query,
            incidents,
        )
    )

    print(
        "\nRetrieved:",
        len(historical_results)
    )

    state.historical_incident_findings = (
        historical_results
    )

    summary = ""

    for incident in historical_results:

        lines = incident.split("\n")

        summary += (
            "\n".join(lines[:6])
            + "\n\n"
        )

    state.historical_incident_summary = (
        summary
    )

    return state


# --------------------------------------------------
# Investigation Node
# --------------------------------------------------

def investigation_node(
    state: InvestigationState,
):

    return llm_investigate(
        state
    )


# --------------------------------------------------
# Knowledge Search Node
# --------------------------------------------------

def knowledge_search_node(
    state: InvestigationState,
):

    article = search_knowledge_base(
        state.root_cause_hypothesis
    )

    state.recommendation_rationale = (
        article
    )

    return state


# --------------------------------------------------
# Recommendation Node
# --------------------------------------------------

def recommendation_node(
    state: InvestigationState,
):

    return generate_recommendations(
        state
    )


# --------------------------------------------------
# Build Graph
# --------------------------------------------------

workflow = StateGraph(
    InvestigationState
)

workflow.add_node(
    "collect_evidence",
    collect_evidence_node,
)

workflow.add_node(
    "historical_search",
    collect_historical_incidents_node,
)


workflow.add_node(
    "investigate",
    investigation_node,
)

workflow.add_node(
    "knowledge_search",
    knowledge_search_node,
)

workflow.add_node(
    "recommendations",
    recommendation_node,
)

workflow.add_node(
    "confidence_guardrail",
    confidence_guardrail,
)

workflow.add_node(
    "evidence_guardrail",
    evidence_guardrail,
)

workflow.set_entry_point(
    "collect_evidence"
)

workflow.add_edge(
    "collect_evidence",
    "historical_search",
)


workflow.add_edge(
    "historical_search",
    "investigate",
)

workflow.add_edge(
    "investigate",
    "confidence_guardrail",
)

workflow.add_edge(
    "confidence_guardrail",
    "evidence_guardrail",
)

workflow.add_edge(
    "evidence_guardrail",
    "knowledge_search",
)

workflow.add_edge(
    "knowledge_search",
    "recommendations",
)

workflow.set_finish_point(
    "recommendations"
)

graph = workflow.compile()