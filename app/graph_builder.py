from langgraph.graph import StateGraph, END

from app.state import AgentState

from app.supervisor_agent import supervisor_agent
from app.retrieval_agent import retrieval_agent
from app.analysis_agent import analysis_agent
from app.tools import select_tool


# =========================
# Build LangGraph Workflow
# =========================

workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("supervisor", supervisor_agent)
workflow.add_node("tool_router", select_tool)
workflow.add_node("retrieval_agent", retrieval_agent)
workflow.add_node("analysis_agent", analysis_agent)

# Entry Point
workflow.set_entry_point("supervisor")


# =========================
# Routing Logic
# =========================

def route_agent(state: AgentState):

    selected_agent = state["selected_agent"]

    if selected_agent == "retrieval_agent":
        return "retrieval_agent"

    return "analysis_agent"


# Supervisor → Tool Router
workflow.add_edge("supervisor", "tool_router")

# Tool Router → Selected Agent
workflow.add_conditional_edges(
    "tool_router",
    route_agent,
    {
        "retrieval_agent": "retrieval_agent",
        "analysis_agent": "analysis_agent"
    }
)

# Final Nodes → END
workflow.add_edge("retrieval_agent", END)
workflow.add_edge("analysis_agent", END)

# Compile Graph
graph = workflow.compile()