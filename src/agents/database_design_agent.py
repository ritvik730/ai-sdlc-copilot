

from src.agents.base_agent import BaseAgent
from src.prompts.database_design_prompt import DATABASE_PROMPT
from src.pydantic_schemas.database_design_output import DatabaseDesignOutput


agent = BaseAgent(DATABASE_PROMPT, output_schema=DatabaseDesignOutput)
def database_design_agent(project_state):

    print("Database desing agent ...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"].model_dump_json(indent=2),
            "architecture": project_state["architecture"].model_dump_json(indent=2)
        }
    )

    return {
        "database_design": response
    }




