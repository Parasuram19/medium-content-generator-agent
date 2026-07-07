from ..config import get_reasoning_llm
from ..prompts.research import RESEARCH_SUMMARY_PROMPT
from ..tools.search import web_search, news_search
from ..tools.paper_parser import search_arxiv

def research_node(state: dict):
    branch = state["selected_branch"]
    depth = state["depth_param"]
    paper_count = state.get("paper_count", 0)  # NEW
    
    # Dynamically select tools based on depth
    max_results = 3 if depth == "light" else 5 if depth == "medium" else 10
    
    # Gather raw data from multiple sources
    web_data = web_search.invoke({"query": branch, "max_results": max_results})
    news_data = news_search.invoke({"query": branch, "max_results": 2}) if depth in ["medium", "deep"] else ""
    
    # NEW: Use paper_count parameter
    paper_data = ""
    if paper_count > 0 and depth == "deep":
        paper_data = search_arxiv.invoke({"query": branch, "max_results": paper_count})
    
    raw_data = f"Web Data:\n{web_data}\n\nNews Data:\n{news_data}\n\nAcademic Papers:\n{paper_data}"
    
    # Summarize using LLM
    llm = get_reasoning_llm()
    messages = RESEARCH_SUMMARY_PROMPT.format_messages(
        branch=branch, 
        depth=depth, 
        raw_data=raw_data
    )
    summary = llm.invoke(messages)
    
    return {"research_data": summary.content}