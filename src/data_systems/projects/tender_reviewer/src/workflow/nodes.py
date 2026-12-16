"""Google ADK workflow nodes.

The uppercase extraction nodes and hard-coded review decision intentionally
preserve the notebook's experimental behavior. Replace them with real
document extraction and evaluation logic before production use.
"""
from __future__ import annotations

from google.adk.agents import Context
from google.adk.workflow import node
from google.adk import Event
from google.genai import types

from data_systems.shared.contracts.ai.llm.capabilities import Modality
from data_systems.projects.tender_reviewer.src.document.pdf_processor import (
    slice_pdf, 
    extract_pages_text
)


@node(name="extract_tender_requirements")
def extract_tender_requirements(node_input: str):
    """EXPERIMENTAL: placeholder transformation, not requirements extraction."""
    return node_input.upper()


@node(name="extract_tender_template")
def extract_tender_template(node_input: str):
    """EXPERIMENTAL: placeholder transformation, not template extraction."""
    return node_input.upper()


@node(name="extract_tender_proposal")
def extract_tender_proposal(ctx: Context):
    supported_modality = ctx.state.get("app:supported_modality")
    proposal_path = ctx.state.get("user:tender_proposal_path")
    selected_pages = ctx.state.get("user:tender_selected_pages")
    debugging = ctx.state.get("app:debugging", False)

    if debugging:
        sliced_data = "Debugging mode: Tender file slicing skipped."
    elif supported_modality == Modality.PDF:
        sliced_data = slice_pdf(proposal_path, selected_pages)
    else:
        sliced_data = extract_pages_text(proposal_path, selected_pages)

    return Event(
        output=sliced_data,
        state={
            "user:tender_file_sliced": True,
            "user:tender_critical_slice": sliced_data,
        },
    )


@node(name="prepare_tender_proposal")
def prepare_tender_proposal(node_input: bytes | str):
    document_part = (
        types.Part.from_bytes(data=node_input, mime_type="application/pdf")
        if isinstance(node_input, bytes)
        else types.Part.from_text(text=node_input)
    )
    return Event(
        output=types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="Analyze this tender document."),
                document_part,
            ],
        )
    )


@node(name="summarize_tender_proposal")
def summarize_tender_proposal(node_input: types.Content, ctx: Context):
    return Event(output=node_input, state={"user:tender_summarized": True})


@node(name="review_tender_proposal")
def review_tender_proposal(node_input: dict, ctx: Context):
    """EXPERIMENTAL: hard-coded rejection; not a real tender evaluation."""
    ctx.state["user:approval_status"] = "REJECTED"
    return node_input
