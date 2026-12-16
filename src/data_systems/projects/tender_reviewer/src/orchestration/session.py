"""ADK session-service factory."""
from google.adk.sessions import DatabaseSessionService


def create_session_service(
    db_url: str = "sqlite+aiosqlite:///./tender_reviewer_sessions.db",
) -> DatabaseSessionService:
    return DatabaseSessionService(db_url=db_url)
