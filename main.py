"""
Main entry point for the price checking agent
"""
import os
from dotenv import load_dotenv
from src.agent import PriceCheckAgent


def main():
    # Load environment variables
    load_dotenv()

    # Validate API keys
    if not os.getenv("SCRAPER_API_KEY"):
        print("Error: SCRAPER_API_KEY not found in .env file")
        print("Please copy .env.example to .env and add your ScraperAPI key")
        return

    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: No LLM API key found")
        print("Please add either OPENAI_API_KEY or ANTHROPIC_API_KEY to your .env file")
        return

    # Choose LLM provider
    llm_provider = "openai" if os.getenv("OPENAI_API_KEY") else "anthropic"

    print("Initializing Price Check Agent...")
    agent = PriceCheckAgent(llm_provider=llm_provider)

    print("\n" + "="*60)
    print("Price Comparison Agent Ready!")
    print("="*60)
    print("\nSupported retailers: Amazon, Walmart, Target")
    print("Enter product URLs to compare (or 'quit' to exit)\n")

    while True:
        user_input = input("\nYour query: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break

        if not user_input:
            continue

        print("\nChecking prices...\n")

        try:
            response = agent.check_prices(user_input)
            print(response)
        except Exception as e:
            print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()