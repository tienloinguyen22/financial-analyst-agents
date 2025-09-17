import io
import json
import requests
from typing import List, Tuple, Optional
from sentence_transformers import SentenceTransformer
from PyPDF2 import PdfReader
from urllib.parse import urlparse
from src.database.init_db import get_connection
from autogen_core.tools import FunctionTool

_embedding_model = None
dimensions = 384

async def get_embedding_model():
  global _embedding_model
  if not _embedding_model:
    _embedding_model = SentenceTransformer('sentence-transformers/paraphrase-MiniLM-L6-v2')
  return _embedding_model

async def get_embedding(text: str) -> List[float]:
  model = await get_embedding_model()
  return model.encode(text).tolist()

async def get_embedding_and_usage(text: str) -> Tuple[List[float], dict]:
  model = await get_embedding_model()
  embedding = model.encode(text).tolist()
  usage = {"prompt_tokens": len(text.split()), "total_tokens": len(text.split())}
  return embedding, usage


def is_pdf_url(url: str) -> bool:
  """Check if the URL points to a PDF file."""
  parsed = urlparse(url)
  return parsed.path.lower().endswith('.pdf')

async def get_content_from_url(url: str) -> Optional[str]:
  """
  Download content from a URL, handling PDF files specifically.

  Args:
      url: The URL to download content from

  Returns:
      str: Extracted text content from the URL, or None if download or parsing fails
  """
  try:
    # Set a reasonable timeout and headers to mimic a browser
    headers = {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()  # Raise an exception for HTTP errors

    if is_pdf_url(url):
      # Handle PDF content
      with io.BytesIO(response.content) as pdf_file:
        reader = PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
          page_text = page.extract_text()
          if page_text:
            text += page_text + "\n"
        return text.strip()
    else:
      # For non-PDF content, return as is (can be extended for HTML parsing if needed)
      return response.text

  except Exception as e:
    print(f"Error processing URL {url}: {str(e)}")
    return None

async def retrieve_knowledge(query: str, max_results: int = 5) -> str:
  """Retrieve knowledge from the database based on the query.

  Args:
    query(str): The query to search for.
    max_results (optional, default=5): The maximum number of results to return.

  Returns:
    str: The retrieved knowledge based on the query.
  """
  print(f"Retrieving knowledge from db for: {query}")
  db = await get_connection()
  model = await get_embedding_model()
  embedding = model.encode(query).tolist()
  results = await db.fetch('SELECT * FROM documents WHERE (embedding <=> $1) > 0.8 ORDER BY embedding <=> $1 DESC LIMIT $2', embedding, max_results)

  response = ""
  for result in results:
    response += result['content'] + "\n\n"

  return response

retrieve_knowledge_tool = FunctionTool(
  func=retrieve_knowledge,
  name="retrieve_knowledge",
  description="Use this function to retrieve knowledge from the database based on the query.",
)



