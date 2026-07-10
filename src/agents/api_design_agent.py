

from src.agents.base_agent import BaseAgent
from src.prompts.api_design_prompt import API_DESIGN_PROMPT
from src.pydantic_schemas.api_design_schema import ApiDesignOutput


agent = BaseAgent(API_DESIGN_PROMPT, output_schema=ApiDesignOutput)
def api_design_agent(project_state):
    print("API Design Agent...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"].model_dump_json(indent=2),
            "architecture": project_state["architecture"].model_dump_json(indent=2),
            "database_design": project_state["database_design"].model_dump_json(indent=2),
        }
    )

    return {
        "api_design": response
    }