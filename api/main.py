from fastapi import FastAPI

from workflows.langgraph_workflow import graph
from models.investigation_state import InvestigationState, IncidentSeverity
from api.schemas import InvestigationRequest, InvestigationResponse

app = FastAPI(
    title="Enterprise AI Incident Copilot",
    description="AI-powered incident investigation assistant.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "application": "Enterprise AI Incident Copilot",
        "status": "running",
        "documentation": "/docs",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/investigate", response_model=InvestigationResponse)
def investigate(request: InvestigationRequest):
    state = InvestigationState(
        incident_id=request.incident_id,
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )
    result = graph.invoke(state)
    return InvestigationResponse(
        root_cause=result["root_cause_hypothesis"],
        confidence=result["confidence_score"],
        recommendations=result["recommendations"],
    )
