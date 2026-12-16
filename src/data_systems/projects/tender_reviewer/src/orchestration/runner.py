"""Execution entry point for the tender-review ADK workflow."""
from __future__ import annotations

from collections.abc import AsyncIterator
from google.adk import Event
from google.adk.runners import Runner
from google.adk.sessions import BaseSessionService
from google.adk.workflow import Workflow
from google.genai import types

from data_systems.projects.tender_reviewer.src.domain.models import Tender
from data_systems.projects.tender_reviewer.src.observability.events import print_event


async def review_tender(
    *,
    app_name: str,
    session_service: BaseSessionService,
    supported_modality,
    workflow: Workflow,
    tender: Tender,
    debugging: bool = False,
    verbose: bool = False,
) -> AsyncIterator[Event]:
    """Run one tender review and yield ADK events to the caller."""
    runner = Runner(
        app_name=app_name,
        node=workflow,
        session_service=session_service,
    )
    # TODO: Consider using user_id-tender_id-review_id as session ID to avoid conflicts and allow multiple reviews per user per tender.
    session = await session_service.create_session(
        app_name=app_name,
        user_id=tender.tender_id, # TODO: Use a real user ID if available
        state={
            "app:debugging": debugging,
            "app:supported_modality": supported_modality,
            "user:tender_file_sliced": False,
            "user:approval_status": "PENDING",
            "user:tender_proposal_path": str(tender.tender_proposal_path),
            "user:tender_selected_pages": tender.tender_selected_pages,
            "user:tender_template_path": str(tender.tender_template_path),
            "user:tender_requirements_path": str(tender.tender_requirements_path),
        },
    )
    message = types.Content(role="user", parts=[types.Part(text="")])

    async for event in runner.run_async(
        user_id=tender.tender_id,
        session_id=session.id,
        new_message=message,
    ):
        if isinstance(event, Event):
            print_event(event, verbose=verbose)
            yield event
