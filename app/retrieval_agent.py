from app.state import AgentState


def retrieval_agent(state: AgentState):

    query = state["user_query"]

    # Simulated retrieval logic
    retrieved_context = f"Retrieved enterprise context for: {query}"

    # Update workflow trace
    state["workflow_trace"].append("Retrieval Agent Executed")

    # Update retrieved context
    state["retrieved_context"] = retrieved_context

    return state