

from src.agents.base_agent import BaseAgent
from src.prompts.developer_prompt import DEVELOPER_PROMPT

agent = BaseAgent(DEVELOPER_PROMPT)
def developer_agent(project_state):
    print("developer agent....")
    
    response = agent.invoke(
        {
            "requirements": project_state["requirements"],
            "architecture": project_state["architecture"],
            "database_design": project_state["database_design"],
            "api_design": project_state["api_design"],
            "reviewer_feedback": project_state["reviewer_feedback"]
        }
    )

    return {
        "generated_code" : response
    }
