from datetime import datetime
from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class IncidentSeverity(str, Enum):
    """
    Enterprise incident priority levels.
    """

    P1 = "P1"
    P2 = "P2"
    P3 = "P3"
    P4 = "P4"


class WorkflowStatus(str, Enum):
    """
    Current workflow stage.
    """

    NEW = "NEW"
    INVESTIGATING = "INVESTIGATING"
    RECOMMENDING = "RECOMMENDING"
    VALIDATED = "VALIDATED"
    COMPLETED = "COMPLETED"


class InvestigationState(BaseModel):
    """
    Shared state object passed between workflow nodes.
    """

    # ------------------------------------------------------------------
    # Incident Information
    # ------------------------------------------------------------------

    incident_id: str

    incident_description: str

    incident_severity: IncidentSeverity = (
        IncidentSeverity.P3
    )

    # ------------------------------------------------------------------
    # Evidence Collected
    # ------------------------------------------------------------------

    log_findings: List[str] = Field(
        default_factory=list
    )

    metric_findings: List[str] = Field(
        default_factory=list
    )

    runbook_findings: List[str] = Field(
        default_factory=list
    )

    historical_incident_findings: List[str] = (
        Field(default_factory=list)
    )

    historical_incident_summary: str = ""

    # ------------------------------------------------------------------
    # Investigation Results
    # ------------------------------------------------------------------

    root_cause_hypothesis: str = ""

    confidence_score: float = 0.0

    investigation_summary: str = ""

    # ------------------------------------------------------------------
    # Decision Support
    # ------------------------------------------------------------------

    recommendations: List[str] = Field(
        default_factory=list
    )

    recommendation_rationale: str = ""

    # ------------------------------------------------------------------
    # Evidence Validation
    # ------------------------------------------------------------------

    evidence_validation_status: bool = (
        False
    )

    evidence_validation_notes: str = ""

    # ------------------------------------------------------------------
    # Confidence Validation
    # ------------------------------------------------------------------

    confidence_validation_status: bool = (
        False
    )

    confidence_validation_notes: str = ""

    # ------------------------------------------------------------------
    # Overall Validation
    # ------------------------------------------------------------------

    validation_status: bool = False

    validation_notes: str = ""

    # ------------------------------------------------------------------
    # Workflow Metadata
    # ------------------------------------------------------------------

    workflow_status: WorkflowStatus = (
        WorkflowStatus.NEW
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )