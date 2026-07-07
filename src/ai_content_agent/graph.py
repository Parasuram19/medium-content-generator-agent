from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from .state import AgentState

# Import nodes
from .nodes.reasoning import reasoning_node
from .nodes.extender import extender_node  # NEW
from .nodes.hitl import hitl_node
from .nodes.research import research_node
from .nodes.math_agent import math_agent_node
from .nodes.content_seo import content_seo_node
from .nodes.image_gen import image_gen_node
from .nodes.reviewer import reviewer_node
from .nodes.docx_formatter import docx_formatter_node


def route_review(state: AgentState):
    if state.get("review_passed"):
        return "format_docx"
    return "rewrite"


def build_graph():
    workflow = StateGraph(AgentState)

    # Add Nodes
    workflow.add_node("reasoning", reasoning_node)
    workflow.add_node("extender", extender_node)  # NEW
    workflow.add_node("hitl", hitl_node)
    workflow.add_node("research", research_node)
    workflow.add_node("math", math_agent_node)
    workflow.add_node("content", content_seo_node)
    workflow.add_node("image", image_gen_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("docx_formatter", docx_formatter_node)

    # Define Edges
    workflow.add_edge(START, "reasoning")
    workflow.add_edge("reasoning", "extender")  # NEW: reasoning -> extender
    workflow.add_edge("extender", "hitl")  # NEW: extender -> hitl
    workflow.add_edge("hitl", "research")
    workflow.add_edge("research", "math")
    workflow.add_edge("math", "content")
    workflow.add_edge("content", "image")
    workflow.add_edge("image", "reviewer")

    # Conditional Edge for Reviewer
    workflow.add_conditional_edges(
        "reviewer",
        route_review,
        {
            "rewrite": "content",
            "format_docx": "docx_formatter"
        }
    )

    # Edge from Formatter to the End
    workflow.add_edge("docx_formatter", END)

    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)