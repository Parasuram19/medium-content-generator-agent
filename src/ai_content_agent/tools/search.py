from langchain_tavily import TavilySearch
from langchain_core.tools import tool

@tool
def web_search(query: str, max_results: int = 5) -> str:
    """Search the web for current information and news using Tavily."""
    search = TavilySearch(max_results=max_results)
    return search.invoke(query)

@tool
def news_search(query: str, max_results: int = 3) -> str:
    """Search specifically for recent news articles."""
    search = TavilySearch(max_results=max_results, search_depth="advanced")
    return search.invoke(f"Latest news and updates on: {query}")