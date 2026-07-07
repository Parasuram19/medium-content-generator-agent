from ..config import get_writer_llm
from ..prompts.review import REVIEWER_PROMPT
from ..utils.helpers import extract_json_from_text

# ISSUE: When review fails, feedback isn't passed back to content node
# FIXED VERSION:
def reviewer_node(state: dict):
    content = state["drafted_content"]
    
    llm = get_writer_llm()
    
    messages = REVIEWER_PROMPT.format_messages(content=content)
    response = llm.invoke(messages)
    
    try:
        review = extract_json_from_text(response.content)
        passed = review.get("pass", False)
        feedback = review.get("feedback", "")
    except ValueError:
        passed = False
        feedback = "Failed to parse review JSON."
        
    return {
        "review_passed": passed,
        "review_feedback": feedback,  # ADDED: Store feedback
        "final_output": content if passed else content  # Don't overwrite with rejection message
    }