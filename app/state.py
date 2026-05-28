from typing import TypedDict, List, Optional


class AgentState(TypedDict):

    # Original user query
    user_query: str

    # Retrieved context from RAG
    retrieved_context: Optional[str]

    # Selected agent
    selected_agent: Optional[str]

    # Tool selected by MCP routing
    selected_tool: Optional[str]

    # Final response
    final_response: Optional[str]

    # Response type
    response_type: Optional[str]

    # Workflow trace
    workflow_trace: List[str]