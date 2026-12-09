from fastapi import FastAPI

from workflows.langgraph_workflow import (
    graph,
)

from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)

from api.schemas import (
    InvestigationRequest,
    InvestigationResponse,
)

app = FastAPI(
    title="Enterprise AI Incident Copilot",
    description="""
AI-powered incident investigation assistant using
LangGraph, Retrieval-Augmented Generation (RAG),
guardrails, and human-in-the-loop workflows.
""",
    version="1.0.0",
)


# --------------------------------------------------
# Health Endpoint
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "application":
        "Enterprise AI Incident Copilot",

        "status":
        "running",

        "documentation":
        "/docs",
    }


# --------------------------------------------------
# Health Check Endpoint
# --------------------------------------------------

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# --------------------------------------------------
# Investigation Endpoint
# --------------------------------------------------

@app.post(
    "/investigate",
    response_model=InvestigationResponse,
)
def investigate(
    request: InvestigationRequest,
):

    state = InvestigationState(
        incident_id=request.incident_id,
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    result = graph.invoke(
        state
    )

    return InvestigationResponse(
        root_cause=result[
            "root_cause_hypothesis"
        ],
        confidence=result[
            "confidence_score"
        ],
        recommendations=result[
            "recommendations"
        ],
    )