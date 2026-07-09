from pydantic import BaseModel

class RequirementOutput(BaseModel):

    functional_requirements: list[str]

    non_functional_requirements: list[str]

    user_stories: list[str]

    assumptions: list[str]