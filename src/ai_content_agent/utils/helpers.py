import json
import re

def extract_json_from_text(text: str) -> dict | list:
    """
    Extracts JSON from a string, handling markdown code blocks and extra text.
    LLMs often wrap JSON in ```json ... ``` or add conversational text.
    """
    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # Try to find JSON object block
    json_match = re.search(r'\{.*\}', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group(0))
        except json.JSONDecodeError:
            pass
            
    # Try to find JSON array block
    list_match = re.search(r'\[.*\]', text, re.DOTALL)
    if list_match:
        try:
            return json.loads(list_match.group(0))
        except json.JSONDecodeError:
            pass
            
    raise ValueError(f"Could not parse JSON from LLM response. Raw text: {text[:200]}...")