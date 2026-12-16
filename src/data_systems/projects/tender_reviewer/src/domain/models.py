"""Domain models for tender review."""
from pathlib import Path
from pydantic import BaseModel, ConfigDict, Field, field_validator


class Tender(BaseModel):
    """Input documents and selected proposal pages for one tender."""

    model_config = ConfigDict(extra="forbid")

    tender_id: str = Field(min_length=1)
    tender_selected_pages: list[int] = Field(min_length=1)
    tender_proposal_path: Path
    tender_template_path: Path
    tender_requirements_path: Path

    @field_validator("tender_selected_pages")
    @classmethod
    def pages_must_be_non_negative(cls, pages: list[int]) -> list[int]:
        if any(page < 0 for page in pages):
            raise ValueError("Selected page indexes must be zero-based and non-negative.")
        return pages
