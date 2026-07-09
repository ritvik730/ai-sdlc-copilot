
import json
import re

from src.agents.base_agent import BaseAgent
from src.prompts.reviewer_prompt import REVIEWER_PROMPT


agent = BaseAgent(REVIEWER_PROMPT)

def reviewer_agent(project_state):
    print("reviewer agent ...")

    response = agent.invoke(
        {
            "requirements": project_state["requirements"],
            "architecture": project_state["architecture"],
            "database_design": project_state["database_design"],
            "api_design": project_state["api_design"],
            "generated_code": project_state["generated_code"]
        }
    )
    print("reviewer raw response:\n", response)

    review = None
    # Try direct JSON parse
    try:
        review = json.loads(response)
    except Exception:
        # Try to extract a JSON object from the response text
        print("json load failed, trying regex extraction...")
        m = re.search(r"\{.*\}", response or "", re.DOTALL)
        if m:
            try:
                review = json.loads(m.group(0))
            except Exception:
                review = None

    if not review:
        # Parsing failed — return a safe default and include raw feedback
        return {
            "approval_status": "REJECTED",
            "reviewer_feedback": response or "",
            "review_count": project_state.get("review_count", 0) + 1
        }

    return {
        "approval_status": review["approval_status"],
        "reviewer_feedback": response,
        "review_count": project_state.get("review_count", 0) + 1
    }