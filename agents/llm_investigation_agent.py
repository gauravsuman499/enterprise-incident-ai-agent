import requests

from config.settings import (
    OLLAMA_URL,
    OLLAMA_MODEL,
)

from models.investigation_state import (
    InvestigationState,
)


def llm_investigate(
    state: InvestigationState,
) -> InvestigationState:

    prompt = f"""
You are a senior Site Reliability Engineer.

Analyze all available evidence.

Give strong consideration to similar historical incidents.
If historical incidents closely match the current incident,
use them as supporting evidence in your root cause analysis.

Current Incident:
{state.incident_description}

Logs:
{chr(10).join(state.log_findings)}

Metrics:
{chr(10).join(state.metric_findings)}

Runbook:
{chr(10).join(state.runbook_findings)}

Historical Incidents:
{chr(10).join(state.historical_incident_findings)}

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

    print("\n=== RAW LLM RESPONSE ===")
    print(result)

    state.investigation_summary = result

    root_cause = ""
    confidence = 0.95

    lines = result.splitlines()

    for line in lines:

        line = line.strip()

        if line.lower().startswith(
            "root cause:"
        ):
            root_cause = (
                line.split(
                    ":",
                    1,
                )[1]
                .strip()
            )

        elif line.lower().startswith(
            "confidence:"
        ):

            confidence_text = (
                line.split(
                    ":",
                    1,
                )[1]
                .strip()
                .lower()
            )

            if confidence_text == "high":
                confidence = 0.95

            elif confidence_text == "medium":
                confidence = 0.75

            elif confidence_text == "low":
                confidence = 0.50

            else:
                try:
                    confidence = (
                        float(confidence_text)
                    )
                except:
                    confidence = 0.95

    state.root_cause_hypothesis = (
        root_cause
    )

    state.confidence_score = (
        confidence
    )

    print("\nPARSED ROOT CAUSE:")
    print(root_cause)

    print("\nPARSED CONFIDENCE:")
    print(confidence)

    return state