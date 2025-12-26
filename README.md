# Agentic E-Commerce

An AI-powered agent built with LangGraph that checks and compares prices across Amazon, Walmart, and Target using ScraperAPI.

## Features

- Multi-retailer price comparison (Amazon, Walmart, Target)
- LangGraph-based agentic workflow
- ScraperAPI integration for reliable scraping
- Support for both OpenAI and Anthropic LLMs
- Automatic price extraction and comparison

## Quick Start

1. Install uv (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Set up the project:
```bash
# Create virtual environment and install dependencies
uv sync

# Set up git hooks (enforces PR workflow)
./.githooks/setup-hooks.sh

# Set up environment variables
cp .env.example .env
# Edit .env and add your API keys
```

3. Run the interactive agent:
```bash
uv run python main.py
```

4. Or try the examples:
```bash
uv run python example.py
```

## Required API Keys

- **ScraperAPI**: Get your free key at https://www.scraperapi.com/
- **OpenAI** OR **Anthropic**: Choose your preferred LLM provider

## Project Structure

```
src/
  scrapers.py  - Scraper implementations for each retailer
  agent.py     - LangGraph agent implementation
main.py        - Interactive CLI
example.py     - Usage examples
```

