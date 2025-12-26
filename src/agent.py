"""
LangGraph agent for price checking across multiple retailers
"""
import os
from typing import TypedDict, Annotated, List
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

from scrapers import ScraperAPIClient, get_scraper_for_url, ProductInfo


class AgentState(TypedDict):
    """State for the price checking agent"""
    messages: Annotated[list, operator.add]
    urls: List[str]
    products: List[ProductInfo]
    comparison_result: str


class PriceCheckAgent:
    """LangGraph agent for checking and comparing prices"""

    def __init__(self, llm_provider: str = "openai"):
        """Initialize the agent with ScraperAPI and LLM"""
        self.scraper_client = ScraperAPIClient()

        # Initialize LLM
        if llm_provider == "openai":
            self.llm = ChatOpenAI(model="gpt-4", temperature=0)
        elif llm_provider == "anthropic":
            self.llm = ChatAnthropic(model="claude-3-5-sonnet-20241022", temperature=0)
        else:
            raise ValueError(f"Unsupported LLM provider: {llm_provider}")

        # Build the graph
        self.app = self._build_graph()

    def _parse_urls(self, state: AgentState) -> dict:
        """Extract product URLs from user message"""
        messages = state["messages"]
        user_message = messages[-1].content

        # Use LLM to extract URLs
        prompt = f"""Extract all product URLs from the following message.
        Return ONLY the URLs, one per line, nothing else.

        Message: {user_message}

        URLs:"""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        urls = [url.strip() for url in response.content.strip().split('\n') if url.strip()]

        return {"urls": urls}

    def _fetch_prices(self, state: AgentState) -> dict:
        """Fetch prices for all URLs"""
        urls = state.get("urls", [])
        products = []

        for url in urls:
            try:
                scraper = get_scraper_for_url(url, self.scraper_client)
                product_info = scraper.get_price(url)
                products.append(product_info)
            except Exception as e:
                products.append(ProductInfo(
                    name="Unknown",
                    price="N/A",
                    url=url,
                    retailer="Unknown",
                    error=str(e)
                ))

        return {"products": products}

    def _compare_prices(self, state: AgentState) -> dict:
        """Compare prices and generate comparison result"""
        products = state.get("products", [])

        if not products:
            return {"comparison_result": "No products found to compare."}

        # Format product information
        product_text = "\n\n".join([
            f"**{p.retailer}**\n"
            f"Product: {p.name}\n"
            f"Price: {p.price}\n"
            f"In Stock: {p.in_stock}\n"
            f"URL: {p.url}\n" +
            (f"Error: {p.error}\n" if p.error else "")
            for p in products
        ])

        # Use LLM to generate comparison
        prompt = f"""You are a price comparison assistant. Analyze the following product information
        and provide a clear, concise comparison. Include:
        1. Which retailer has the best price
        2. Any availability issues
        3. Price differences
        4. A recommendation

        Product Information:
        {product_text}

        Provide your analysis:"""

        response = self.llm.invoke([HumanMessage(content=prompt)])

        return {"comparison_result": response.content}

    def _format_response(self, state: AgentState) -> dict:
        """Format the final response to the user"""
        comparison = state.get("comparison_result", "No comparison available")
        products = state.get("products", [])

        # Build detailed response
        response_parts = ["Here's what I found:\n"]

        for product in products:
            response_parts.append(
                f"\n**{product.retailer}**: {product.price}"
                f"{' (Out of Stock)' if not product.in_stock else ''}"
                f"{f' - Error: {product.error}' if product.error else ''}"
            )

        response_parts.append(f"\n\n{comparison}")

        final_response = "\n".join(response_parts)

        return {"messages": [AIMessage(content=final_response)]}

    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(AgentState)

        # Add nodes
        workflow.add_node("parse_urls", self._parse_urls)
        workflow.add_node("fetch_prices", self._fetch_prices)
        workflow.add_node("compare_prices", self._compare_prices)
        workflow.add_node("format_response", self._format_response)

        # Add edges
        workflow.set_entry_point("parse_urls")
        workflow.add_edge("parse_urls", "fetch_prices")
        workflow.add_edge("fetch_prices", "compare_prices")
        workflow.add_edge("compare_prices", "format_response")
        workflow.add_edge("format_response", END)

        return workflow.compile()

    def check_prices(self, message: str) -> str:
        """Main method to check prices from a user message"""
        result = self.app.invoke({
            "messages": [HumanMessage(content=message)]
        })

        return result["messages"][-1].content


if __name__ == "__main__":
    # Example usage
    agent = PriceCheckAgent(llm_provider="openai")  # or "anthropic"

    response = agent.check_prices(
        "Compare prices for these items:\n"
        "https://www.amazon.com/dp/B08N5WRWNW\n"
        "https://www.walmart.com/ip/..."
    )

    print(response)