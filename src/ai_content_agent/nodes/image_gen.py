from ..config import get_writer_llm
from langchain_core.messages import HumanMessage

def image_gen_node(state: dict):
    content = state["drafted_content"]
    
    prompt = f"""
    Based on the following blog post, generate a highly detailed, descriptive prompt for an AI image generator (like Midjourney or DALL-E 3).
    The image should be a striking, professional header image for the article.
    Return ONLY the image prompt text, no conversational filler.
    
    Content Summary: {content[:1000]}...
    """
    llm = get_writer_llm()
    response = llm.invoke([HumanMessage(content=prompt)])
    
    # Mocking the image URL since we don't have a DALL-E key in this setup
    import hashlib
    img_hash = hashlib.md5(response.content.encode()).hexdigest()[:8]
    
    return {
        "image_prompt": response.content,
        "drafted_content": state["drafted_content"] + f"\n\n![Header Image](https://image-gen-mock.com/{img_hash}.png)"
    }