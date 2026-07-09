

from src.agents.base_agent import BaseAgent
from src.prompts.database_design_prompt import DATABASE_PROMPT


agent = BaseAgent(DATABASE_PROMPT)
def database_design_agent(project_state):

    print("Database desing agent ...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"],
            "architecture": project_state["architecture"]
        }
    )

    return {
        "database_design": response
    }




