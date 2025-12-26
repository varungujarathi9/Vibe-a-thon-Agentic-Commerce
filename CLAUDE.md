# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Agentic E-Commerce is an AI-powered price comparison tool that uses LangGraph to orchestrate an agent workflow that scrapes and compares prices across Amazon, Walmart, and Target.

## Development Commands

### Environment Setup
```bash
# Install dependencies and create virtual environment
uv sync

# Set up environment variables
cp .env.example .env
# Edit .env and add SCRAPER_API_KEY and either OPENAI_API_KEY or ANTHROPIC_API_KEY
```

### Running the Application
```bash
# Run interactive CLI
uv run python main.py

# Run examples
uv run python example.py
```

### Code Formatting
```bash
# Format code with black
uv run black src/ *.py

# Lint with ruff
uv run ruff check src/ *.py
```

## Architecture

### LangGraph Workflow (src/agent.py)

The agent uses a **StateGraph** with 4 sequential nodes:

1. **parse_urls**: Uses LLM to extract product URLs from natural language input
2. **fetch_prices**: Calls retailer-specific scrapers in parallel for each URL
3. **compare_prices**: Uses LLM to analyze results and generate comparison
4. **format_response**: Formats final output for user

**State Management**: The `AgentState` TypedDict flows through all nodes, accumulating:
- `messages`: Conversation history (using `operator.add` for accumulation)
- `urls`: Extracted product URLs
- `products`: List of `ProductInfo` dataclass instances
- `comparison_result`: LLM-generated analysis

**LLM Flexibility**: Agent supports both OpenAI (`gpt-4`) and Anthropic (`claude-3-5-sonnet-20241022`) via the `llm_provider` parameter.

### Scraper Architecture (src/scrapers.py)

**ScraperAPIClient**: Base client that wraps ScraperAPI's HTTP endpoint. All scrapers use this client to handle anti-bot measures, proxies, and JavaScript rendering (`render_js=True` for dynamic content).

**Retailer Scrapers**: Each retailer (Amazon, Walmart, Target) has a dedicated scraper class with a `get_price(url)` method that:
- Fetches HTML via ScraperAPI
- Parses with BeautifulSoup
- Uses multiple CSS selector fallbacks (retailers change selectors frequently)
- Returns a `ProductInfo` dataclass with price, name, stock status, and any errors

**get_scraper_for_url()**: Factory function that routes URLs to the correct scraper based on domain detection.

### Entry Points

- **main.py**: Interactive CLI with REPL loop for continuous queries
- **example.py**: Demonstrates single product checks and multi-retailer comparisons

## API Keys Required

- **SCRAPER_API_KEY**: ScraperAPI handles proxying and anti-bot measures (free tier: 5,000 requests/month)
- **OPENAI_API_KEY** or **ANTHROPIC_API_KEY**: For LLM-powered URL extraction and price comparison analysis

## Important Implementation Details

- **CSS Selector Fragility**: Retailers frequently change their HTML structure. Each scraper has multiple selector fallbacks in `price_selectors` arrays.
- **JavaScript Rendering**: All scrapers use `render_js=True` because product pages load prices dynamically.
- **Error Handling**: Scrapers return `ProductInfo` with `error` field rather than raising exceptions, allowing partial results.
- **LLM Role**: The LLM handles two tasks: (1) extracting URLs from free-form text, (2) generating comparative analysis from structured price data.

## Documentation Guidelines

### Technical Design Documents

Design docs are stored in `/docs/technical-design-docs/`. Remind users to create design docs **before implementing** complex features. Do NOT create design docs yourself - prompt the user to plan their work.

Situations that warrant design doc reminders:
- Adding new features (price history, notifications, user accounts)
- Major refactoring (changing scraper architecture, workflow redesign)
- Integration with new services or APIs
- Performance optimization work
- Data model changes

### Architecture Decision Records (ADRs)

ADRs are stored in `/docs/adr/`. Remind users to create ADRs **after making** significant architectural decisions. Do NOT create ADRs yourself - prompt the user to document their decisions.

Situations that warrant ADR reminders:
- Choosing between scraping services (ScraperAPI vs BrightData vs Playwright)
- Adding new LLM providers or changing LLM architecture
- Modifying the LangGraph workflow structure
- Changing error handling or retry strategies
- Adding new retailers or data sources
- Adopting new patterns or conventions