from src.graphs.sdlc_graph import build_graph


def print_section(title: str, data):
    print("\n")
    print("=" * 80)
    print(title)
    print("=" * 80)

    if data is None:
        print("Not Available")
    elif hasattr(data, "model_dump_json"):
        print(data.model_dump_json(indent=2))
    else:
        print(data)


def main():

    app = build_graph()

    project_idea = input("Enter Project Idea: ")

    initial_state = {
        "project_idea": project_idea,
        "review_count": 0,
    }

    result = app.invoke(initial_state)

    print_section("REQUIREMENTS", result.get("requirements"))

    print_section("ARCHITECTURE", result.get("architecture"))

    print_section("DATABASE DESIGN", result.get("database_design"))

    print_section("API DESIGN", result.get("api_design"))

    print_section("IMPLEMENTATION PLAN", result.get("generated_code"))

    print_section("REVIEW FEEDBACK", result.get("reviewer_feedback"))

    print_section("REVIEW COUNT", result.get("review_count"))


if __name__ == "__main__":
    print("Starting AI SDLC Copilot...")
    main()