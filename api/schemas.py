from pydantic import BaseModel


class InvestigationRequest(
    BaseModel
):
    incident_id: str


class InvestigationResponse(
    BaseModel
):
    root_cause: str
    confidence: float
    recommendations: list[str]