from dataclasses import dataclass
import json
from typing import List, Optional
from autogen_core.tools import FunctionTool
import newspaper

@dataclass
class ArticleData:
  title: str
  authors: List[str]
  text: str
  summary: str

async def get_article_data(url: str) -> Optional[ArticleData]:
  """Read and get article data from a URL.

  Args:
    url (str): The URL of the article.

  Returns:
    Optional[ArticleData]: The article data.
  """
  try:
    article = newspaper.article(url)
    return ArticleData(
      title=article.title,
      authors=article.authors,
      text=article.text,
      summary=article.summary,
    )
  except Exception as e:
    print(f"Error parsing article: {e}")
    return None

async def read_article(url: str) -> str:
  """Use this function to read an article from a URL.

  Args:
    url (str): The URL of the article.

  Returns:
    str: JSON containing the article author, publish date, and text.
  """
  try:
    article_data = await get_article_data(url)
    if article_data:
      return json.dumps(article_data, indent=2)
    else:
      return f"Article from URL {url} not found"
  except Exception as e:
    return f"Error reading article from URL {url}: {e}"

get_article_data_tool = FunctionTool(
  func=get_article_data,
  name="get_article_data",
  description="Use this function to get article data from a URL.",
)
read_article_tool = FunctionTool(
  func=read_article,
  name="read_article",
  description="Use this function to read an article from a URL.",
)

