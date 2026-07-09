
from typing import TypedDict


class ProjectState(TypedDict):
    project_idea : str
    requirements : str
    architecture : str
    database_design : str
    api_design : str
    generated_code: str
    reviewer_feedback: str
    review_count: int
    approval_status: str

