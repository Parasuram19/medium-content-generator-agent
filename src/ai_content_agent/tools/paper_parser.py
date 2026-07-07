from langchain_community.tools.arxiv.tool import ArxivQueryRun
from langchain_core.tools import tool

@tool
def search_arxiv(query: str) -> str:
    """Search Arxiv for academic papers and return their titles and abstracts. 
    Use this for deep technical and mathematical research."""
    arxiv_tool = ArxivQueryRun()
    return arxiv_tool.invoke(query)