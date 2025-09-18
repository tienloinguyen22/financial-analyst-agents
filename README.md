# Financial Analyst Agents

An AI-powered financial analysis platform that leverages multiple data sources and AI models to provide comprehensive financial research and analysis.

## 🚀 Features

- **Multi-Agent System**: Specialized AI agents for different financial analysis tasks
- **Comprehensive Data Integration**:
  - Real-time stock data and financial metrics via yfinance
  - Web search and news aggregation
  - Article content extraction and analysis
  - Document processing and embedding
- **Advanced Analytics**:
  - Technical indicators and chart analysis
  - Fundamental analysis and financial ratios
  - News sentiment analysis
  - Trend analysis and predictions

## 🛠️ Tech Stack

- **Backend**: Python 3.13+
- **AI/ML**:
  - AutoGen for multi-agent systems
  - Sentence Transformers for embeddings
  - Azure AI for model hosting
- **Database**: PostgreSQL with pgvector for vector search
- **Data Sources**:
  - Yahoo Finance API
  - DuckDuckGo Search
  - Web scraping for news articles

## 🚀 Getting Started

### Prerequisites

- Python 3.13 or higher
- PostgreSQL 13+ with pgvector extension
- Azure AI services account (for model hosting)
- API keys for required services

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/financial-analyst-agents.git
   cd financial-analyst-agents
   ```

2. Set up a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e .
   ```

3. Set up environment variables:
   ```bash
   cp .env.sample .env
   # Edit .env with your configuration
   ```

4. Set up the database:
   - Ensure PostgreSQL is running
   - Create a new database (default: `financial_analyst_agents`)
   - Install the pgvector extension:
     ```sql
     CREATE EXTENSION IF NOT EXISTS vector;
     ```

5. Run database migrations:
   ```bash
   # Install golang-migrate
   brew install golang-migrate

   # Apply migrations
   migrate -path ./migrations -database "<postgres_url>/financial_analyst_agents?sslmode=disable" up

   # To create a new migration:
   migrate create -ext sql -dir ./migrations <migration-name>
   ```

## 🏃‍♂️ Usage

### Running the Agents

1. Start the research agent:
   ```bash
   python main.py --example research_agent
   ```

2. Analyze a stock:
   ```bash
   python main.py --example stock_agent
   ```

3. Process and chunk documents:
   ```bash
   python main.py --example chunking_agent
   ```

## 🤖 Available Agents

### Research Agent
Performs in-depth financial research by gathering and analyzing information from multiple sources.

### Stock Analysis Agent
Provides comprehensive analysis of stocks including:
- Price history and technical indicators
- Company fundamentals
- Analyst recommendations
- News sentiment

### Document Processing Agent
Processes and chunks financial documents for analysis and knowledge retrieval.
