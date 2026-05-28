from app.state import AgentState


def analysis_agent(state: AgentState):

    query = state["user_query"]

    # Default response type
    response_type = "text"

    # Simple response format detection
    if "table" in query.lower():
        response_type = "table"

    elif "chart" in query.lower() or "pie" in query.lower():
        response_type = "chart"

    # Simulated final response
    final_response = f"Analysis completed for query: {query}"

    # Update workflow trace
    state["workflow_trace"].append("Analysis Agent Executed")

    # Update state
    state["response_type"] = response_type
    state["final_response"] = final_response

    return state