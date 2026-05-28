from fastapi import FastAPI

from app.graph_builder import graph


app = FastAPI(
    title="Multi-Agent AI Workflow System",
    description="Enterprise Multi-Agent AI System using LangGraph and MCP Orchestration",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Multi-Agent AI Workflow System Running Successfully"
    }


@app.get("/ask")
def ask_question(question: str):

    # Initial Workflow State
    initial_state = {
        "user_query": question,
        "retrieved_context": None,
        "selected_agent": None,
        "selected_tool": None,
        "final_response": None,
        "response_type": None,
        "workflow_trace": []
    }

    # Execute LangGraph Workflow
    result = graph.invoke(initial_state)

    return {
        "question": question,
        "selected_agent": result["selected_agent"],
        "selected_tool": result["selected_tool"],
        "response_type": result["response_type"],
        "final_response": result["final_response"],
        "workflow_trace": result["workflow_trace"]
    }