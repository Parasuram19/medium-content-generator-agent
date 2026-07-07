from ..config import get_reasoning_llm
from ..tools.math_tools import execute_python_code
from langchain_core.messages import HumanMessage, SystemMessage

def math_agent_node(state: dict):
    research = state["research_data"]
    depth = state["depth_param"]
    math_required = state.get("math_required", True)  # NEW
    
    # Skip if math not required OR light depth
    if not math_required or depth == "light":
        return {"verified_math": "Math verification skipped."}

    llm = get_reasoning_llm()
    
    prompt = f"""
    Analyze the following research. Extract any mathematical formulas, calculations, or data points.
    Write a Python script using the `execute_python_code` tool to calculate and verify these math problems.
    Ensure you print the final verified results in the Python script.
    
    Research: {research}
    """
    
    llm_with_tools = llm.bind_tools([execute_python_code])
    
    messages = [
        SystemMessage(content="You are a math expert. Use the provided tool to verify calculations."),
        HumanMessage(content=prompt)
    ]
    
    try:
        response = llm_with_tools.invoke(messages)
        
        verified_math = ""
        if response.tool_calls:
            for tool_call in response.tool_calls:
                if tool_call["name"] == "execute_python_code":
                    try:
                        tool_output = execute_python_code.invoke(tool_call["args"])
                        verified_math += f"Verified Math Output:\n{tool_output}\n\n"
                    except Exception as e:
                        verified_math += f"Math execution error: {str(e)}\n"
                        
        return {"verified_math": verified_math or "Math verification completed."}
    except Exception as e:
        return {"verified_math": f"Math agent error: {str(e)}"}