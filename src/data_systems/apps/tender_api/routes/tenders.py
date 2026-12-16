from fastapi import APIRouter, HTTPException
from data_systems.apps.tender_api.schemas.tenders import (
    TenderSubmission, 
    TenderSubmissionAccepted
)

router = APIRouter(prefix="/tenders", tags=["tenders"])


@router.post("", response_model=TenderSubmissionAccepted, status_code=202)
async def submit_tender(payload: TenderSubmission):
    """Scaffold endpoint.

    Next step: delegate to a service that creates a persistent job and runs
    the ADK workflow in a background worker. Do not execute a long workflow
    inline in this request handler.
    """
    raise HTTPException(
        status_code=501,
        detail="Tender submission service is not wired up yet.",
    )
