from pydantic import BaseModel

from enum import Enum

class ApprovalStatus(str, Enum):
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class ReviewOutput(BaseModel):
    approval_status: ApprovalStatus
    review_summary: str
    issues_found: list[str]
    suggested_improvements: list[str]
