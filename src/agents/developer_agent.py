

from src.agents.base_agent import BaseAgent
from src.prompts.developer_prompt import DEVELOPER_PROMPT
from src.pydantic_schemas.developer_schema import DeveloperOutput

agent = BaseAgent(DEVELOPER_PROMPT, output_schema=DeveloperOutput)
def developer_agent(project_state):
    print("developer agent....")
    
    reviewer_feedback = project_state.get("reviewer_feedback")
    response = agent.invoke(
        {
            "requirements": project_state["requirements"].model_dump_json(indent=2),
            "architecture": project_state["architecture"].model_dump_json(indent=2),
            "database_design": project_state["database_design"].model_dump_json(indent=2),
            "api_design": project_state["api_design"].model_dump_json(indent=2),
            "reviewer_feedback": (
                reviewer_feedback.model_dump_json(indent=2)
                if reviewer_feedback
                else "No previous review feedback. Generate the initial implementation."
            ),
        }
    )

    return {
        "generated_code" : response
    }
