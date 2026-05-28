from app.state import AgentState


def select_tool(state: AgentState):

    query = state["user_query"].lower()

    selected_tool = "default_tool"

    # Tool routing logic
    if "chart" in query or "pie" in query:
        selected_tool = "visualization_tool"

    elif "table" in query:
        selected_tool = "table_tool"

    elif "document" in query or "retrieve" in query:
        selected_tool = "retrieval_tool"

    # Update workflow trace
    state["workflow_trace"].append("Tool Routing Executed")

    # Update selected tool
    state["selected_tool"] = selected_tool

    return state