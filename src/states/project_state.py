
from typing import TypedDict

from src.pydantic_schemas.api_design_schema import ApiDesignOutput
from src.pydantic_schemas.architecture_output import ArchitectureOutput
from src.pydantic_schemas.database_design_output import DatabaseDesignOutput
from src.pydantic_schemas.developer_schema import DeveloperOutput
from src.pydantic_schemas.requirement_schema import RequirementOutput
from src.pydantic_schemas.reviewer_schema import ReviewOutput

class ProjectState(TypedDict):
    
    project_idea: str
    requirements: RequirementOutput
    architecture: ArchitectureOutput
    database_design: DatabaseDesignOutput
    api_design: ApiDesignOutput
    generated_code: DeveloperOutput
    reviewer_feedback: ReviewOutput
    review_count: int
