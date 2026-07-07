from langgraph.types import interrupt

def hitl_node(state: dict):
    article_indexes = state.get("article_indexes", [])
    
    # Format the display message with titles and briefs
    display_options = []
    for idx, article in enumerate(article_indexes, 1):
        title = article.get("title", f"Branch {idx}")
        brief = article.get("brief", "No description available")
        display_options.append(f"{title}\n   → {brief}")
    
    # This pauses the graph and sends the branches to the UI/CLI
    user_choice = interrupt({
        "message": "Please select an article to generate:",
        "options": display_options,
        "raw_options": [article.get("title", "") for article in article_indexes]
    })
    
    # Find the selected branch index
    selected_title = user_choice
    selected_index = 0
    for idx, article in enumerate(article_indexes):
        if article.get("title") == selected_title:
            selected_index = idx
            break
    
    return {
        "selected_branch": selected_title,
        "selected_branch_index": selected_index
    }