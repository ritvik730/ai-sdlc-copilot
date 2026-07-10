

from src.agents.base_agent import BaseAgent
from src.prompts.architecture_prompts import ARCHITECTURE_PROMPT
from src.pydantic_schemas.architecture_output import ArchitectureOutput


agent = BaseAgent(ARCHITECTURE_PROMPT, output_schema=ArchitectureOutput)
def architecture_agent(project_state):

    print("Architecture agent....")
    response = agent.invoke(
        {
            "requirements" : project_state["requirements"].model_dump_json(indent=2),
        }
    )

    return {
        "architecture": response
    }
    