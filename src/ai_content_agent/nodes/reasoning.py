from ..config import get_reasoning_llm
from ..prompts.reasoning import REASONING_PROMPT
from ..utils.helpers import extract_json_from_text

def reasoning_node(state: dict):
    llm = get_reasoning_llm()
    topic = state["base_topic"]
    
    # Use the updated prompt for 10 branches with Tree of Thought
    messages = REASONING_PROMPT.format_messages(topic=topic)
    response = llm.invoke(messages)
    
    try:
        result = extract_json_from_text(response.content)
        branches = result.get("branches", [])
        branch_details = result.get("details", [])
    except ValueError:
        # Fallback
        branches = [f"Default Branch {i+1}" for i in range(10)]
        branch_details = [{"title": b, "brief": "Default description"} for b in branches]
        
    return {
        "generated_branches": branches,
        "branch_details": branch_details
    }