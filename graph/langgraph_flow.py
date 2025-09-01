from langgraph.graph import StateGraph, END
from typing import TypedDict
from tools.text_tool import generate_text
from tools.diagram_tool import generate_text_and_diagram
from router.decision_router import router_decision

class AgentState(TypedDict):
    input: str
    output: str
    svg: str

def text_agent(state: AgentState) -> AgentState:
    output = generate_text(state["input"])
    return {"input": state["input"], "output": output, "svg": ""}

def text_image_agent(state: AgentState) -> AgentState:
    result = generate_text_and_diagram(state["input"])
    return {
        "input": state["input"],
        "output": result["explanation"],
        "svg": result["svg"]
    }

def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("text_agent", text_agent)
    graph.add_node("text_image_agent", text_image_agent)

    graph.set_conditional_entry_point(
        router_decision,
        {
            "text_agent": "text_agent",
            "text_image_agent": "text_image_agent"
        }
    )

    graph.add_edge("text_agent", END)
    graph.add_edge("text_image_agent", END)

    return graph.compile()
