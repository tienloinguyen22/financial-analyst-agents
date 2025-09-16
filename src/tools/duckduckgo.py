import json
from ddgs import DDGS
from autogen_core.tools import FunctionTool

async def duckduckgo_search(query: str, max_results: int = 5) -> str:
  """Use this function to search DuckDuckGo for a query.

  Args:
    query(str): The query to search for.
    max_results (optional, default=5): The maximum number of results to return.

  Returns:
    The result from DuckDuckGo.
  """
  print(f"Searching DDG for: {query}")
  ddgs = DDGS()
  results = ddgs.text(query, max_results=max_results)
  return json.dumps(results, indent=2)

async def duckduckgo_news(query: str, max_results: int = 5) -> str:
  """Use this function to get the latest news from DuckDuckGo.

  Args:
    query(str): The query to search for.
    max_results (optional, default=5): The maximum number of results to return.

  Returns:
    The latest news from DuckDuckGo.
  """
  print(f"Searching DDG news for: {query}")
  ddgs = DDGS()
  results = ddgs.news(query, max_results=max_results)
  return json.dumps(results, indent=2)

duckduckgo_search_tool = FunctionTool(
  func=duckduckgo_search,
  name="duckduckgo_search",
  description="Use this function to search DuckDuckGo for a query.",
)
duckduckgo_news_tool = FunctionTool(
  func=duckduckgo_news,
  name="duckduckgo_news",
  description="Use this function to get the latest news from DuckDuckGo.",
)
