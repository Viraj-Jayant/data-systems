"""ADK graph definition."""
from google.adk.workflow import Edge, START, JoinNode, Workflow

from data_systems.projects.tender_reviewer.src.workflow.nodes import (
    extract_tender_requirements,
    extract_tender_template,
    extract_tender_proposal,
    prepare_tender_proposal,
    summarize_tender_proposal,
    review_tender_proposal,
)


def build_workflow() -> Workflow:
    join_tender_inputs = JoinNode(name="join_tender_inputs")
    edges = [
        Edge(from_node=START, to_node=extract_tender_template),
        Edge(from_node=START, to_node=extract_tender_requirements),
        Edge(from_node=extract_tender_template, to_node=extract_tender_proposal),
        Edge(from_node=extract_tender_proposal, to_node=prepare_tender_proposal),
        Edge(from_node=prepare_tender_proposal, to_node=summarize_tender_proposal),
        Edge(from_node=extract_tender_requirements, to_node=join_tender_inputs),
        Edge(from_node=summarize_tender_proposal, to_node=join_tender_inputs),
        Edge(from_node=join_tender_inputs, to_node=review_tender_proposal),
    ]
    return Workflow(name="tender_review_workflow", edges=edges)
