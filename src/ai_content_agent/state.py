from typing import TypedDict, List, Literal, Any, Optional
from langchain_core.messages import BaseMessage

class BranchDetail(TypedDict):
    title: str
    brief: str
    subheadings: List[str]

class AgentState(TypedDict):
    # Inputs
    base_topic: str
    depth_param: Literal["light", "medium", "deep"]
    content_amount: Literal["low", "mid", "high"]  # NEW
    math_required: bool  # NEW
    paper_count: int  # NEW (0, 2, or 4)
    
    # Branching & HITL
    generated_branches: List[str]  # Just titles
    branch_details: List[BranchDetail]  # NEW: titles + briefs
    article_indexes: List[BranchDetail]  # NEW: detailed indexes
    selected_branch: str
    selected_branch_index: int  # NEW: track which branch was selected
    
    # Research & Math
    research_data: str 
    verified_math: str 
    
    # Content & Media
    drafted_content: str
    image_prompt: str
    
    # Final Output & Routing
    final_output: str
    review_passed: bool
    review_feedback: Optional[str]
    
    # LangGraph internal message history
    messages: List[BaseMessage]