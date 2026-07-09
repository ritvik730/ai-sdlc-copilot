

from src.agents.base_agent import BaseAgent
from src.prompts.api_design_prompt import API_DESIGN_PROMPT


agent = BaseAgent(API_DESIGN_PROMPT)
def api_design_agent(project_state):

    print("Api design agent ...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"],
            "architecture": project_state["architecture"],
            "database_design": project_state["database_design"]
        }
    )

    return {
        "api_design": response
    }