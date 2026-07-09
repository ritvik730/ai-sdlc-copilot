

from src.agents.base_agent import BaseAgent
from src.prompts.architecture_prompts import ARCHITECTURE_PROMPT


agent = BaseAgent(ARCHITECTURE_PROMPT)
def architecture_agent(project_state):

    print("Architecture agent....")
    response = agent.invoke(
        {
            "requirements" : project_state["requirements"]
        }
    )

    return {
        "architecture": response
    }
    