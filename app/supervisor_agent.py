from app.state import AgentState


def supervisor_agent(state: AgentState):

    query = state["user_query"].lower()

    # Default route
    selected_agent = "analysis_agent"

    # Simple routing logic
    if "document" in query or "retrieve" in query:
        selected_agent = "retrieval_agent"

    elif "chart" in query or "table" in query:
        selected_agent = "analysis_agent"

    # Update workflow trace
    state["workflow_trace"].append("Supervisor Agent Executed")

    # Update selected agent
    state["selected_agent"] = selected_agent

    return state