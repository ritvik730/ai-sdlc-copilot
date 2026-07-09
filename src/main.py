

from src.agents.requirement_agent import requirement_agent
from src.graphs.sdlc_graph import build_graph
from src.states.project_state import ProjectState


def main():

    
    app = build_graph()
    project_idea = input("Enter project idea: ")
    
    
    result = app.invoke(
        {
            "project_idea": project_idea,
            "requirements": "",
            "architecture": "",
            "database_design": "",
            "api_design": "",
            "generated_code": "",
            "reviewer_feedback": "",
            "review_count": 0,
        }
    )

    print("\n")
    print("=" * 80)
    print("REQUIREMENTS")
    print("=" * 80)
    print(result["requirements"])

    print("\n")
    print("=" * 80)
    print("ARCHITECTURE")
    print("=" * 80)
    print(result["architecture"])

    print("\n")
    print("=" * 80)
    print("DATABASE DESIGN")
    print("=" * 80)
    print(result["database_design"])

    print("\n")
    print("=" * 80)
    print("API DESIGN")
    print("=" * 80)
    print(result["api_design"])

    print("\n")
    print("=" * 80)
    print("GENERATED CODE")
    print("=" * 80)
    print(result["generated_code"])

    print("\n")
    print("=" * 80)
    print("REVIEW FEEDBACK")
    print("=" * 80)
    print(result["reviewer_feedback"])

    print("\n")
    print("=" * 80)
    print("REVIEW COUNT")
    print("=" * 80)
    print(result["review_count"])

if __name__ == '__main__':

    print("Starting project")
    main()
    