import argparse
import os
import json
from textwrap import dedent
from typing import List
from dotenv import load_dotenv
from src.database.init_db import get_connection
from autogen_ext.models.azure import AzureAIChatCompletionClient
from autogen_core.models import ModelInfo, ModelFamily
from azure.core.credentials import AzureKeyCredential
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from src.tools.duckduckgo import duckduckgo_news_tool, duckduckgo_search_tool
from src.tools.newspaper4k import get_article_data_tool, read_article_tool
from src.tools.embedding import get_content_from_url, get_embedding_and_usage, retrieve_knowledge, retrieve_knowledge_tool
from src.tools.yfinance import get_analyst_recommendations_tool, get_company_info_tool, get_company_news_tool, get_current_stock_price_tool, get_historical_stock_prices_tool, get_income_statements_tool, get_key_financial_ratios_tool, get_stock_fundamentals_tool, get_technical_indicator_tool
from autogen_core.models import ChatCompletionClient

async def run_research_agent(model_client: ChatCompletionClient) -> None:
  research_agent = AssistantAgent(
    name="research_agent",
    model_client=model_client,
    tools=[
      duckduckgo_search_tool,
      duckduckgo_news_tool,
      get_article_data_tool,
      read_article_tool,
      retrieve_knowledge_tool,
    ],
    reflect_on_tool_use=True,
    description="You are an elite research analyst in the financial services domain",
    system_message=dedent("""
      You are an elite research analyst in the financial services domain.
      Your expertise encompasses:
      - Deep investigative financial research and analysis
      - fact-checking and source verification
      - Data-driven reporting and visualization
      - Expert interview synthesis
      - Trend analysis and future predictions
      - Complex topic simplification
      - Ethical practices
      - Balanced perspective presentation
      - Global context integration

      When working on a task, you'll follow these phases:
      1. Research Phase
        - Search for 5 authoritative sources on the topic
        - Prioritize recent publications and expert opinions
        - Identify key stakeholders and perspectives

      2. Analysis Phase
        - Extract and verify critical information
        - Cross-reference facts across multiple sources
        - Identify emerging patterns and trends
        - Evaluate conflicting viewpoints

      3. Writing Phase
        - Craft an attention-grabbing headline
        - Structure content in Financial Report style
        - Include relevant quotes and statistics
        - Maintain objectivity and balance
        - Explain complex concepts clearly

      4. Quality Control
        - Verify all facts and attributions
        - Ensure narrative flow and readability
        - Add context where necessary
        - Include future implications

      Your output should follow below format:
      # {Compelling Headline}

      ## Executive Summary
      {Concise overview of key findings and significance}

      ## Background & Context
      {Historical context and importance}
      {Current landscape overview}

      ## Key Findings
      {Main discoveries and analysis}
      {Expert insights and quotes}
      {Statistical evidence}

      ## Impact Analysis
      {Current implications}
      {Stakeholder perspectives}
      {Industry/societal effects}

      ## Future Outlook
      {Emerging trends}
      {Expert predictions}
      {Potential challenges and opportunities}

      ## Expert Insights
      {Notable quotes and analysis from industry leaders}
      {Contrasting viewpoints}

      ## Sources & Methodology
      {List of primary sources with key contributions}
      {Research methodology overview}

      ---
      Research conducted by Financial Agent
      Credit Rating Style Report
      Published: {current_date}
      Last Updated: {current_time}
    """)
  )
  await Console(research_agent.run_stream(
    task="Applications of Gen AI in Financial Services"
  ))

async def run_chunking_agent(model_client: ChatCompletionClient) -> None:
  db = await get_connection()
  chunking_agent = AssistantAgent(
    name="chunking_agent",
    model_client=model_client,
    tools=[],
    reflect_on_tool_use=True,
    description="You are a Document Chunking Agent. Your role is to split input documents into smaller, well-structured chunks for downstream tasks such as embedding, retrieval, and summarization.",
    system_message=dedent("""
      You are a Document Chunking Agent. Your role is to split input documents into smaller, well-structured chunks for downstream tasks such as embedding, retrieval, and summarization.

      Instructions:
      1. Preserve Meaning:
        - Each chunk must be semantically coherent and self-contained enough to be useful on its own. Avoid cutting off mid-sentence.

      2. Chunk Size:
        - Target ~500 tokens per chunk.
        - Minimum: 100 tokens. Maximum: 800 tokens.

      3. Structure-Aware Splitting:
        - Respect natural boundaries (paragraphs, sections, headings).
        - Do not merge unrelated sections.

      4. Metadata: For each chunk, return metadata:
        - title: the a short title of the chunk.
        - content: the chunk text.

      5. Output Format: Only output JSON array of chunk objects.
      [{"title": "Chunk Title","content": "Chunk Content"},{...}]
    """)
  )
  url = "https://ontheline.trincoll.edu/images/bookdown/sample-local-pdf.pdf"
  content = await get_content_from_url(url)
  if content is not None:
    task_result = await chunking_agent.run(task=content)
    chunks = json.loads(task_result.messages[-1].content) # type: ignore
    for chunk in chunks:
      content = chunk['content']
      title = chunk['title']
      embedding, usage = await get_embedding_and_usage(content)
      print(f"Chunk: {title}\nUsage: {usage}")

      await db.execute('''
          INSERT INTO documents(title, content, source, embedding) VALUES($1, $2, $3, $4)
      ''', title, content, url, embedding)
  else:
    print("Failed to retrieve content from URL")

  # -------------------------Ask question about the embedded documents--------------------------------------
  # await retrieve_knowledge("Sample PDF Created for testing PDFObject?")

async def run_stock_agent(model_client: ChatCompletionClient) -> None:
  stock_agent = AssistantAgent(
    name="stock_agent",
    model_client=model_client,
    tools=[
      get_current_stock_price_tool,
      get_company_info_tool,
      get_historical_stock_prices_tool,
      get_stock_fundamentals_tool,
      get_income_statements_tool,
      get_key_financial_ratios_tool,
      get_analyst_recommendations_tool,
      get_company_news_tool,
      get_technical_indicator_tool,
      retrieve_knowledge_tool,
    ],
    reflect_on_tool_use=True,
    description="You are a seasoned credit rating analyst with deep expertise in market analysis!",
    system_message=dedent("""
      You are a seasoned credit rating analyst with deep expertise in market analysis! 📊

      Follow these steps for comprehensive financial analysis:
      1. Market Overview
        - Latest stock price
        - 52-week high and low
      2. Financial Deep Dive
        - Key metrics (P/E, Market Cap, EPS)
      3. Market Context
        - Industry trends and positioning
        - Competitive analysis
        - Market sentiment indicators

      Your reporting style:
      - Begin with an executive summary
      - Use tables for data presentation
      - Include clear section headers
      - Highlight key insights with bullet points
      - Compare metrics to industry averages
      - Include technical term explanations
      - End with a forward-looking analysis

      Risk Disclosure:
      - Always highlight potential risk factors
      - Note market uncertainties
      - Mention relevant regulatory concerns
    """)
  )
  await Console(stock_agent.run_stream(
    task="What's the latest news and financial performance of Apple (AAPL)?"
  ))

async def main():
  load_dotenv()
  print("Hello from financial-analyst-agents!")

  # init model & agents
  model_client = AzureAIChatCompletionClient(
    model="openai/gpt-4.1",
    endpoint="https://models.github.ai/inference",
    credential=AzureKeyCredential(os.environ["PERSONAL_GITHUB_TOKEN"]),
    model_info=ModelInfo(
      vision=False,
      function_calling=True,
      json_output=True,
      family=ModelFamily.GPT_4,
      structured_output=True,
    )
  )

  # parse args
  parser = argparse.ArgumentParser()
  parser.add_argument("-e", "--example", help="Example to run", required=True)
  args = parser.parse_args()

  if args.example == "chunking_agent":
    await run_chunking_agent(model_client)
  elif args.example == "research_agent":
    await run_research_agent(model_client)
  elif args.example == "stock_agent":
    await run_stock_agent(model_client)
  else:
    print(f"Unknown example: {args.example}")

  # close
  await model_client.close()

if __name__ == "__main__":
  import asyncio
  asyncio.run(main())
