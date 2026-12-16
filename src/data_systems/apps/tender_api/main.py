"""FastAPI application entry point."""
from fastapi import FastAPI

from data_systems.apps.tender_api.routes.health import router as health_router
from data_systems.apps.tender_api.routes.tenders import router as tenders_router

app = FastAPI(
    title="Tender Reviewer API",
    version="0.1.0",
    description="HTTP interface for the data-systems tender-reviewer project.",
)

app.include_router(health_router)
app.include_router(tenders_router, prefix="/api/v1")
