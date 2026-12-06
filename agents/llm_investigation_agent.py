import requests

from config.settings import (
    OLLAMA_MODEL,
    OLLAMA_URL,
)
from models.investigation_state import (
    InvestigationState,
)


def llm_investigate(
    state: InvestigationState,
) -> InvestigationState:

    prompt = f"""
You are a senior Site Reliability Engineer.

Analyze the incident evidence and determine:

1. Most likely root cause
2. Confidence score between 0 and 1
3. Brief explanation

Incident:
{state.incident_description}

Logs:
{chr(10).join(state.log_findings)}

Metrics:
{chr(10).join(state.metric_findings)}

Runbook:
{chr(10).join(state.runbook_findings)}

Return ONLY:

Root Cause:
Confidence:
Explanation:
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=280,
    )

    result = response.json()["response"]

    state.investigation_summary = result

    state.root_cause_hypothesis = result

    state.confidence_score = 0.95

    return state