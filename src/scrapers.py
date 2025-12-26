"""
Price scrapers for different e-commerce platforms using ScraperAPI
"""
import os
import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict
from dataclasses import dataclass


@dataclass
class ProductInfo:
    """Product information data class"""
    name: str
    price: str
    url: str
    retailer: str
    currency: str = "USD"
    in_stock: bool = True
    error: Optional[str] = None


class ScraperAPIClient:
    """Client for ScraperAPI with e-commerce specific features"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("SCRAPER_API_KEY")
        if not self.api_key:
            raise ValueError("ScraperAPI key not found. Set SCRAPER_API_KEY environment variable.")

        self.base_url = "http://api.scraperapi.com"

    def fetch_page(self, url: str, render_js: bool = False) -> str:
        """Fetch page content using ScraperAPI"""
        params = {
            'api_key': self.api_key,
            'url': url,
            'render': 'true' if render_js else 'false'
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=60)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error fetching {url}: {str(e)}")


class AmazonScraper:
    """Amazon product price scraper"""

    def __init__(self, scraper_client: ScraperAPIClient):
        self.client = scraper_client

    def get_price(self, url: str) -> ProductInfo:
        """Extract price and product info from Amazon URL"""
        try:
            html = self.client.fetch_page(url, render_js=True)
            soup = BeautifulSoup(html, 'html.parser')

            # Extract product title
            title_elem = soup.select_one('#productTitle')
            product_name = title_elem.get_text().strip() if title_elem else "Unknown Product"

            # Try multiple price selectors (Amazon changes these frequently)
            price = None
            price_selectors = [
                ('span.a-price-whole', lambda e: e.get_text().strip()),
                ('span.a-offscreen', lambda e: e.get_text().strip()),
                ('span#priceblock_dealprice', lambda e: e.get_text().strip()),
                ('span#priceblock_ourprice', lambda e: e.get_text().strip()),
                ('span.a-price span.a-offscreen', lambda e: e.get_text().strip()),
            ]

            for selector, extractor in price_selectors:
                elem = soup.select_one(selector)
                if elem:
                    price = extractor(elem)
                    # Clean price
                    price = price.replace('$', '').replace(',', '').strip()
                    if price:
                        break

            # Check stock status
            in_stock = True
            availability = soup.select_one('#availability span')
            if availability and 'unavailable' in availability.get_text().lower():
                in_stock = False

            if not price:
                return ProductInfo(
                    name=product_name,
                    price="N/A",
                    url=url,
                    retailer="Amazon",
                    error="Price not found on page"
                )

            return ProductInfo(
                name=product_name,
                price=f"${price}",
                url=url,
                retailer="Amazon",
                in_stock=in_stock
            )

        except Exception as e:
            return ProductInfo(
                name="Unknown",
                price="N/A",
                url=url,
                retailer="Amazon",
                error=str(e)
            )


class WalmartScraper:
    """Walmart product price scraper"""

    def __init__(self, scraper_client: ScraperAPIClient):
        self.client = scraper_client

    def get_price(self, url: str) -> ProductInfo:
        """Extract price and product info from Walmart URL"""
        try:
            html = self.client.fetch_page(url, render_js=True)
            soup = BeautifulSoup(html, 'html.parser')

            # Extract product title
            title_elem = soup.select_one('h1[itemprop="name"]')
            if not title_elem:
                title_elem = soup.select_one('h1')
            product_name = title_elem.get_text().strip() if title_elem else "Unknown Product"

            # Try to find price
            price = None
            price_selectors = [
                'span[itemprop="price"]',
                'span.price-characteristic',
                '[data-testid="price-wrap"] span',
            ]

            for selector in price_selectors:
                elem = soup.select_one(selector)
                if elem:
                    price = elem.get_text().strip()
                    price = price.replace('$', '').replace(',', '').strip()
                    if price and price.replace('.', '').isdigit():
                        break

            if not price:
                return ProductInfo(
                    name=product_name,
                    price="N/A",
                    url=url,
                    retailer="Walmart",
                    error="Price not found on page"
                )

            return ProductInfo(
                name=product_name,
                price=f"${price}",
                url=url,
                retailer="Walmart"
            )

        except Exception as e:
            return ProductInfo(
                name="Unknown",
                price="N/A",
                url=url,
                retailer="Walmart",
                error=str(e)
            )


class TargetScraper:
    """Target product price scraper"""

    def __init__(self, scraper_client: ScraperAPIClient):
        self.client = scraper_client

    def get_price(self, url: str) -> ProductInfo:
        """Extract price and product info from Target URL"""
        try:
            html = self.client.fetch_page(url, render_js=True)
            soup = BeautifulSoup(html, 'html.parser')

            # Extract product title
            title_elem = soup.select_one('h1[data-test="product-title"]')
            if not title_elem:
                title_elem = soup.select_one('h1')
            product_name = title_elem.get_text().strip() if title_elem else "Unknown Product"

            # Try to find price
            price = None
            price_selectors = [
                'span[data-test="product-price"]',
                'div[data-test="product-price"] span',
            ]

            for selector in price_selectors:
                elem = soup.select_one(selector)
                if elem:
                    price = elem.get_text().strip()
                    price = price.replace('$', '').replace(',', '').strip()
                    if price and price.replace('.', '').isdigit():
                        break

            if not price:
                return ProductInfo(
                    name=product_name,
                    price="N/A",
                    url=url,
                    retailer="Target",
                    error="Price not found on page"
                )

            return ProductInfo(
                name=product_name,
                price=f"${price}",
                url=url,
                retailer="Target"
            )

        except Exception as e:
            return ProductInfo(
                name="Unknown",
                price="N/A",
                url=url,
                retailer="Target",
                error=str(e)
            )


def get_scraper_for_url(url: str, scraper_client: ScraperAPIClient):
    """Get the appropriate scraper based on URL"""
    url_lower = url.lower()

    if 'amazon.com' in url_lower:
        return AmazonScraper(scraper_client)
    elif 'walmart.com' in url_lower:
        return WalmartScraper(scraper_client)
    elif 'target.com' in url_lower:
        return TargetScraper(scraper_client)
    else:
        raise ValueError(f"Unsupported retailer URL: {url}")