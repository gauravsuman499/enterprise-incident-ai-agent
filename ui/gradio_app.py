import gradio as gr

from workflows.langgraph_workflow import graph

from models.investigation_state import (
    InvestigationState,
    IncidentSeverity,
)


def investigate_incident(
    incident_id,
):

    state = InvestigationState(
        incident_id=incident_id,
        incident_description="",
        incident_severity=IncidentSeverity.P1,
    )

    result = graph.invoke(
        state
    )

    recommendations = "\n".join(
        [
            f"• {r}"
            for r in result[
                "recommendations"
            ]
        ]
    )

    return (
        result[
            "root_cause_hypothesis"
        ],
        result[
            "confidence_score"
        ],
        recommendations,
    )


with gr.Blocks() as demo:

    gr.Markdown(
        """
        # Enterprise AI Incident Investigation Copilot

        AI-powered incident investigation workflow using:

        - LangGraph
        - Retrieval-Augmented Generation
        - Guardrails
        - Human-in-the-Loop Review
        """
    )

    with gr.Row():

        incident_id = gr.Textbox(
            label="Incident ID",
            value="INC-1001",
        )

    run_button = gr.Button(
        "Investigate Incident"
    )

    root_cause = gr.Textbox(
        label="Root Cause",
        lines=2,
    )

    confidence = gr.Number(
        label="Confidence Score"
    )

    recommendations = gr.Textbox(
        label="Recommendations",
        lines=8,
    )

    run_button.click(
        fn=investigate_incident,
        inputs=incident_id,
        outputs=[
            root_cause,
            confidence,
            recommendations,
        ],
    )

demo.launch()