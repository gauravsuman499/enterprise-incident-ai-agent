from dataclasses import dataclass, field
from enum import Enum


class IncidentSeverity(str, Enum):
    P1 = "P1"
    P2 = "P2"
    P3 = "P3"
    P4 = "P4"


@dataclass
class InvestigationState:
    incident_id: str
    incident_description: str = ""
    incident_severity: IncidentSeverity = IncidentSeverity.P1
    root_cause_hypothesis: str = ""
    confidence_score: float = 0.0
    recommendations: list[str] = field(default_factory=list)
