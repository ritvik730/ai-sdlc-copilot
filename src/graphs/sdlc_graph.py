
from langgraph.graph import START, END, StateGraph

from src.agents.api_design_agent import api_design_agent
from src.agents.database_design_agent import database_design_agent
from src.agents.architecture_agent import architecture_agent
from src.agents.requirement_agent import requirement_agent
from src.agents.developer_agent import developer_agent
from src.agents.reviewer_agent import reviewer_agent
from src.states.project_state import ProjectState
from src.utils.constants import *



def build_graph():

    graph_builder = StateGraph(ProjectState)
    graph_builder.add_node(REQ_AGENT, requirement_agent)
    graph_builder.add_node(ARCH_AGENT, architecture_agent)
    graph_builder.add_node(DBDESIGN_AGENT, database_design_agent)
    graph_builder.add_node(API_DESIGN_AGENT, api_design_agent)
    graph_builder.add_node(DEVELOPER_AGENT, developer_agent)
    graph_builder.add_node(REVIEWER_AGENT, reviewer_agent)
    
    graph_builder.add_edge(START, REQ_AGENT)
    graph_builder.add_edge(REQ_AGENT, ARCH_AGENT)
    graph_builder.add_edge(ARCH_AGENT, DBDESIGN_AGENT)
    graph_builder.add_edge(DBDESIGN_AGENT, API_DESIGN_AGENT)
    graph_builder.add_edge(API_DESIGN_AGENT, DEVELOPER_AGENT)
    graph_builder.add_edge(DEVELOPER_AGENT, REVIEWER_AGENT)
    graph_builder.add_conditional_edges(
        REVIEWER_AGENT, route_after_review, {
            "approved": END,
            "rework": DEVELOPER_AGENT
        }
    )
    
    return graph_builder.compile()


def route_after_review(project_state):

    if project_state["reviewer_feedback"].approval_status == "APPROVED":
        return "approved"

    if project_state["review_count"] >= 3:
        return "approved"

    return "rework"