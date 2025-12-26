"""
Example usage of the price checking agent
"""
import os
from dotenv import load_dotenv
from src.agent import PriceCheckAgent

load_dotenv()


def example_single_product():
    """Example: Check price for a single product"""
    print("Example 1: Single Product Price Check")
    print("="*60)

    agent = PriceCheckAgent(llm_provider="openai")  # or "anthropic"

    response = agent.check_prices(
        "What's the price of this Amazon product? "
        "https://www.amazon.com/dp/B08N5WRWNW"
    )

    print(response)


def example_price_comparison():
    """Example: Compare prices across retailers"""
    print("\n\nExample 2: Multi-Retailer Price Comparison")
    print("="*60)

    agent = PriceCheckAgent(llm_provider="openai")

    response = agent.check_prices(
        """Compare prices for the PlayStation 5:
        - Amazon: https://www.amazon.com/dp/B0CL5KNB9M
        - Walmart: https://www.walmart.com/ip/Sony-PlayStation-5-PS5-Disc-Console/1736740710
        - Target: https://www.target.com/p/playstation-5-console/-/A-81114595

        Which one should I buy?
        """
    )

    print(response)


def example_multiple_items():
    """Example: Check multiple different items"""
    print("\n\nExample 3: Multiple Different Items")
    print("="*60)

    agent = PriceCheckAgent(llm_provider="openai")

    response = agent.check_prices(
        """I'm shopping for these items, can you check the prices?
        1. https://www.amazon.com/dp/B09G9FPHY6
        2. https://www.walmart.com/ip/Apple-AirPods-Pro-2nd-Generation/1752657021
        """
    )

    print(response)


if __name__ == "__main__":
    # Run examples
    example_single_product()
    # example_price_comparison()
    # example_multiple_items()