import json
import yfinance as yf
from autogen_core.tools import FunctionTool

async def get_current_stock_price(symbol: str) -> str:
  """
  Use this function to get the current stock price for a given symbol.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: The current stock price or error message.
  """
  try:
    print(f"Getting current stock price for {symbol}")
    stock = yf.Ticker(symbol)
    current_price = stock.info.get("regularMarketPrice", stock.info.get("currentPrice"))
    return f"{current_price:.4f}" if current_price else f"Could not get current price for {symbol}"
  except Exception as e:
    return f"Error getting current stock price for {symbol}: {e}"

async def get_company_info(symbol: str) -> str:
  """Use this function to get company information and overview for a given stock symbol.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: JSON containing company profile and overview.
  """
  try:
    print(f"Getting company info for {symbol}")
    stock = yf.Ticker(symbol)
    company_info_full = stock.info
    if company_info_full is None:
      return f"Could not get company info for {symbol}"

    return json.dumps({
        "Name": company_info_full.get("shortName"),
        "Symbol": company_info_full.get("symbol"),
        "Current Stock Price": f"{company_info_full.get('regularMarketPrice', company_info_full.get('currentPrice'))} {company_info_full.get('currency', 'USD')}",
        "Market Cap": f"{company_info_full.get('marketCap', company_info_full.get('enterpriseValue'))} {company_info_full.get('currency', 'USD')}",
        "Sector": company_info_full.get("sector"),
        "Industry": company_info_full.get("industry"),
        "Address": company_info_full.get("address1"),
        "City": company_info_full.get("city"),
        "State": company_info_full.get("state"),
        "Zip": company_info_full.get("zip"),
        "Country": company_info_full.get("country"),
        "EPS": company_info_full.get("trailingEps"),
        "P/E Ratio": company_info_full.get("trailingPE"),
        "52 Week Low": company_info_full.get("fiftyTwoWeekLow"),
        "52 Week High": company_info_full.get("fiftyTwoWeekHigh"),
        "50 Day Average": company_info_full.get("fiftyDayAverage"),
        "200 Day Average": company_info_full.get("twoHundredDayAverage"),
        "Website": company_info_full.get("website"),
        "Summary": company_info_full.get("longBusinessSummary"),
        "Analyst Recommendation": company_info_full.get("recommendationKey"),
        "Number Of Analyst Opinions": company_info_full.get("numberOfAnalystOpinions"),
        "Employees": company_info_full.get("fullTimeEmployees"),
        "Total Cash": company_info_full.get("totalCash"),
        "Free Cash flow": company_info_full.get("freeCashflow"),
        "Operating Cash flow": company_info_full.get("operatingCashflow"),
        "EBITDA": company_info_full.get("ebitda"),
        "Revenue Growth": company_info_full.get("revenueGrowth"),
        "Gross Margins": company_info_full.get("grossMargins"),
        "Ebitda Margins": company_info_full.get("ebitdaMargins"),
    }, indent=2)
  except Exception as e:
    return f"Error getting company info for {symbol}: {e}"

async def get_historical_stock_prices(symbol: str, period: str = "1mo", interval: str = "1d") -> str:
  """
  Use this function to get the historical stock price for a given symbol.

  Args:
    symbol (str): The stock symbol.
    period (str): The period for which to retrieve historical prices. Defaults to "1mo". Valid periods: 1d,5d,1mo,3mo,6mo,1y,2y,5y,10y,ytd,max
    interval (str): The interval between data points. Defaults to "1d". Valid intervals: 1d,5d,1wk,1mo,3mo

  Returns:
    str: The current stock price or error message.
  """
  try:
    print(f"Getting historical stock prices for {symbol}")
    stock = yf.Ticker(symbol)
    historical_data = stock.history(period=period, interval=interval)
    return historical_data.to_json(orient="index") or f"Could not get historical stock prices for {symbol}"
  except Exception as e:
    return f"Error getting historical stock prices for {symbol}: {e}"

async def get_stock_fundamentals(symbol: str) -> str:
  """Use this function to get fundamental data for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: A JSON string containing fundamental data or an error message.
    Keys:
      - 'symbol': The stock symbol.
      - 'company_name': The long name of the company.
      - 'sector': The sector to which the company belongs.
      - 'industry': The industry to which the company belongs.
      - 'market_cap': The market capitalization of the company.
      - 'pe_ratio': The forward price-to-earnings ratio.
      - 'pb_ratio': The price-to-book ratio.
      - 'dividend_yield': The dividend yield.
      - 'eps': The trailing earnings per share.
      - 'beta': The beta value of the stock.
      - '52_week_high': The 52-week high price of the stock.
      - '52_week_low': The 52-week low price of the stock.
  """
  try:
    print(f"Getting stock fundamentals for {symbol}")
    stock = yf.Ticker(symbol)
    info = stock.info
    return json.dumps({
      "symbol": symbol,
      "company_name": info.get("longName", ""),
      "sector": info.get("sector", ""),
      "industry": info.get("industry", ""),
      "market_cap": info.get("marketCap", "N/A"),
      "pe_ratio": info.get("forwardPE", "N/A"),
      "pb_ratio": info.get("priceToBook", "N/A"),
      "dividend_yield": info.get("dividendYield", "N/A"),
      "eps": info.get("trailingEps", "N/A"),
      "beta": info.get("beta", "N/A"),
      "52_week_high": info.get("fiftyTwoWeekHigh", "N/A"),
      "52_week_low": info.get("fiftyTwoWeekLow", "N/A"),
    }, indent=2)
  except Exception as e:
    return f"Error getting stock fundamentals for {symbol}: {e}"

async def get_income_statements(symbol: str) -> str:
  """Use this function to get the income statements for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: A JSON string containing income statements or an error message.
  """
  try:
    print(f"Getting income statements for {symbol}")
    stock = yf.Ticker(symbol)
    return stock.financials.to_json(orient="index") or f"Could not get income statements for {symbol}"
  except Exception as e:
    return f"Error getting income statements for {symbol}: {e}"

async def get_key_financial_ratios(symbol: str) -> str:
  """Use this function to get the key financial ratios for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: A JSON string containing key financial ratios or an error message.
  """
  try:
    print(f"Getting key financial ratios for {symbol}")
    stock = yf.Ticker(symbol)
    key_ratios = stock.info
    return json.dumps(key_ratios, indent=2)
  except Exception as e:
    return f"Error getting key financial ratios for {symbol}: {e}"

async def get_analyst_recommendations(symbol: str) -> str:
  """Use this function to get the analyst recommendations for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.

  Returns:
    str: A JSON string containing analyst recommendations or an error message.
  """
  try:
    print(f"Getting analyst recommendations for {symbol}")
    stock = yf.Ticker(symbol)
    return stock.recommendations.to_json(orient="index") # type: ignore
  except Exception as e:
    return f"Error getting analyst recommendations for {symbol}: {e}"

async def get_company_news(symbol: str, num_stories: int = 3) -> str:
  """Use this function to get the company news for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.
    num_stories (int): The number of news stories to return. Defaults to 3.

  Returns:
    str: A JSON string containing company news or an error message.
  """
  try:
    print(f"Getting company news for {symbol}")
    stock = yf.Ticker(symbol)
    news = stock.news
    return json.dumps(news[:num_stories], indent=2)
  except Exception as e:
    return f"Error getting company news for {symbol}: {e}"

async def get_technical_indicator(symbol: str, period: str = "3mo") -> str:
  """Use this function to get the technical indicator for a given stock symbol yfinance API.

  Args:
    symbol (str): The stock symbol.
    period (str): The period for which to retrieve technical indicator. Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max. Defaults to 3mo.

  Returns:
    str: A JSON string containing technical indicator or an error message.
  """
  try:
    print(f"Getting technical indicator for {symbol}")
    stock = yf.Ticker(symbol)
    return stock.history(period=period).to_json(orient="index") # type: ignore
  except Exception as e:
    return f"Error getting technical indicator for {symbol}: {e}"

get_current_stock_price_tool = FunctionTool(
  func=get_current_stock_price,
  name="get_current_stock_price",
  description="Use this function to get the current stock price for a given symbol.",
)
get_company_info_tool = FunctionTool(
  func=get_company_info,
  name="get_company_info",
  description="Use this function to get company information and overview for a given stock symbol.",
)
get_historical_stock_prices_tool = FunctionTool(
  func=get_historical_stock_prices,
  name="get_historical_stock_prices",
  description="Use this function to get the historical stock price for a given symbol.",
)
get_stock_fundamentals_tool = FunctionTool(
  func=get_stock_fundamentals,
  name="get_stock_fundamentals",
  description="Use this function to get fundamental data for a given stock symbol yfinance API.",
)
get_income_statements_tool = FunctionTool(
  func=get_income_statements,
  name="get_income_statements",
  description="Use this function to get the income statements for a given stock symbol yfinance API.",
)
get_key_financial_ratios_tool = FunctionTool(
  func=get_key_financial_ratios,
  name="get_key_financial_ratios",
  description="Use this function to get the key financial ratios for a given stock symbol yfinance API.",
)
get_analyst_recommendations_tool = FunctionTool(
  func=get_analyst_recommendations,
  name="get_analyst_recommendations",
  description="Use this function to get the analyst recommendations for a given stock symbol yfinance API.",
)
get_company_news_tool = FunctionTool(
  func=get_company_news,
  name="get_company_news",
  description="Use this function to get the company news for a given stock symbol yfinance API.",
)
get_technical_indicator_tool = FunctionTool(
  func=get_technical_indicator,
  name="get_technical_indicator",
  description="Use this function to get the technical indicator for a given stock symbol yfinance API.",
)







