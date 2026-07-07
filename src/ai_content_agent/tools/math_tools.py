from langchain_experimental.tools import PythonREPLTool
from langchain_core.tools import tool

# Initialize the Python REPL environment
python_repl = PythonREPLTool()

@tool
def execute_python_code(code: str) -> str:
    """Executes python code and returns the output. 
    Use this for complex math calculations, data analysis, or verifying formulas.
    Ensure you print the final result in the code."""
    return python_repl.invoke(code)