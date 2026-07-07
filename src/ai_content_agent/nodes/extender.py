from ..config import get_writer_llm
from ..prompts.extender import EXTENDER_PROMPT
from ..utils.helpers import extract_json_from_text

def extender_node(state: dict):
    llm = get_writer_llm()
    branch_details = state["branch_details"]
    topic = state["base_topic"]
    
    # Generate detailed subheadings and index for each branch
    messages = EXTENDER_PROMPT.format_messages(
        topic=topic,
        branches_json=str(branch_details)
    )
    
    response = llm.invoke(messages)
    
    try:
        article_indexes = extract_json_from_text(response.content)
    except ValueError:
        # Fallback: create basic indexes
        article_indexes = []
        for branch in branch_details:
            article_indexes.append({
                "title": branch["title"],
                "brief": branch["brief"],
                "subheadings": ["Introduction", "Main Content", "Conclusion"]
            })
    
    return {"article_indexes": article_indexes}