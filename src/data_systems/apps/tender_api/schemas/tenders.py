from pydantic import BaseModel, Field


class TenderSubmission(BaseModel):
    tender_id: str = Field(min_length=1)
    tender_proposal_path: str
    tender_template_path: str
    tender_requirements_path: str
    tender_selected_pages: list[int] = Field(min_length=1)


class TenderSubmissionAccepted(BaseModel):
    job_id: str
    status: str
