
from src.agents.base_agent import BaseAgent
from src.prompts.requirements_prompt import REQUIREMENT_PROMPT
from src.pydantic_schemas.requirement_schema import RequirementOutput


agent = BaseAgent(REQUIREMENT_PROMPT, output_schema=RequirementOutput)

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