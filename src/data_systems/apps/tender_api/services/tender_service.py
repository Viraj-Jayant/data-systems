"""Application service boundary.

Keep HTTP concerns out of the tender_reviewer package. Implement job creation,
workflow invocation, persistence and status retrieval here (or delegate to a
worker adapter).
"""
from data_systems.projects.tender_reviewer.src.domain.models import Tender

class TenderService:
    async def submit(self, tender: Tender) -> str:
        raise NotImplementedError("Wire this service to a job store and ADK runner.")
