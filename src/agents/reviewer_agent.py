
import json
import re

from src.agents.base_agent import BaseAgent
from src.prompts.reviewer_prompt import REVIEWER_PROMPT
from src.pydantic_schemas.reviewer_schema import ReviewOutput


agent = BaseAgent(REVIEWER_PROMPT, output_schema=ReviewOutput)

def reviewer_agent(project_state):
    print("reviewer agent ...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"].model_dump_json(indent=2),
            "architecture": project_state["architecture"].model_dump_json(indent=2),
            "database_design": project_state["database_design"].model_dump_json(indent=2),
            "api_design": project_state["api_design"].model_dump_json(indent=2),
            "generated_code": project_state["generated_code"].model_dump_json(indent=2)
        }
    )
    

    return {
        "reviewer_feedback": response,
        "review_count": project_state["review_count"] + 1,
    }