
from src.agents.base_agent import BaseAgent
from src.prompts.requirements_prompt import REQUIREMENT_PROMPT


agent = BaseAgent(REQUIREMENT_PROMPT)

def requirement_agent(project_state):
    print("requirement agent....")
    
    response = agent.invoke(
        {
            "project_idea": project_state["project_idea"]
        }
    )

    return {
        "requirements" : response
    }