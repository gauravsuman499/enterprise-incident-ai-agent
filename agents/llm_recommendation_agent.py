import requests

from config.settings import (
    OLLAMA_MODEL,
    OLLAMA_URL,
)


def generate_recommendation_report(
    incident_summary: str,
    root_cause: str,
    knowledge_article: str,
) -> str:
    """
    Generate investigation recommendations
    using a local Ollama model.
    """

    prompt = f"""
You are a senior site reliability engineer.

Incident Summary:
{incident_summary}

Root Cause:
{root_cause}

Knowledge Article:
{knowledge_article}

Generate:

1. Executive Summary
2. Root Cause Analysis
3. Recommended Actions
4. Risk Assessment
5. Next Steps

Be concise and professional.
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180,
    )

    return response.json()["response"]