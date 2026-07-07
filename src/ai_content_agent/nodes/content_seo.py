from ..config import get_writer_llm
# FIX: Import the format_feedback helper
from ..prompts.content import CONTENT_WRITER_PROMPT, format_feedback

def content_seo_node(state: dict):
    branch = state["selected_branch"]
    research = state["research_data"]
    math = state["verified_math"]
    depth = state["depth_param"]
    content_amount = state.get("content_amount", "mid")
    math_required = state.get("math_required", True)
    
    llm = get_writer_llm()
    
    # Check if this is a rewrite
    feedback = state.get("review_feedback", "")
    
    # Determine word count based on content_amount
    word_count_map = {"low": 2000, "mid": 4500, "high": 7000}
    target_words = word_count_map.get(content_amount, 4500)
    
    # FIX: Format the feedback string using the helper function
    feedback_text = format_feedback(feedback)
    
    # Use the modular prompt with the correctly named variable 'feedback_section'
    messages = CONTENT_WRITER_PROMPT.format_messages(
        branch=branch,
        research_data=research,
        math_data=math if math_required else "No math integration required",
        depth=depth,
        target_words=target_words,
        feedback_section=feedback_text  # FIX: Match the {feedback_section} variable in the prompt
    )
    
    response = llm.invoke(messages)
    
    return {"drafted_content": response.content}