"""
Jumia SEO Scraper Module
Handles web scraping of Jumia product pages for SEO analysis
"""

import requests
from bs4 import BeautifulSoup
import time
from typing import Dict, List, Optional


class JumiaScraper:
    """Scraper for Jumia Morocco product pages"""

    def __init__(self, delay: int = 2):
        """
        Initialize the scraper

        Args:
            delay: Delay in seconds between requests (default: 2)
        """
        self.delay = delay
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Educational SEO Audit Tool) AppleWebKit/537.36'
        }
        self.base_url = 'https://www.jumia.ma'

    def get_product_urls(self, category_url: str, max_products: int = 100) -> List[str]:
        """
        Extract product URLs from category pages

        Args:
            category_url: URL of the category page
            max_products: Maximum number of product URLs to collect

        Returns:
            List of product URLs
        """
        product_urls = []
        page = 1

        print(f"Collecting product URLs from {category_url}...")

        while len(product_urls) < max_products:
            try:
                # Build paginated URL
                paginated_url = f"{category_url}?page={page}"
                response = requests.get(paginated_url, headers=self.headers, timeout=10)
                response.raise_for_status()

                soup = BeautifulSoup(response.content, 'lxml')

                # Find product links (adjust selector based on Jumia's HTML structure)
                products = soup.select('article.prd a.core')

                if not products:
                    print(f"No more products found on page {page}")
                    break

                for product in products:
                    if len(product_urls) >= max_products:
                        break

                    href = product.get('href')
                    if href:
                        full_url = self.base_url + href if href.startswith('/') else href
                        if full_url not in product_urls:
                            product_urls.append(full_url)

                print(f"Page {page}: Collected {len(product_urls)}/{max_products} URLs")
                page += 1
                time.sleep(self.delay)

            except Exception as e:
                print(f"Error collecting URLs from page {page}: {str(e)}")
                break

        return product_urls[:max_products]

    def scrape_product_page(self, url: str) -> Optional[Dict]:
        """
        Scrape a single product page and extract SEO data

        Args:
            url: Product page URL

        Returns:
            Dictionary containing extracted data or None if error
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'lxml')

            # Extract data
            data = {
                'url': url,
                'title': self._extract_title(soup),
                'title_length': 0,
                'meta_description': self._extract_meta_description(soup),
                'meta_description_length': 0,
                'h1_count': 0,
                'h1_content': [],
                'h2_count': 0,
                'total_images': 0,
                'images_without_alt': 0,
                'content_word_count': 0,
                'price': self._extract_price(soup),
                'category': self._extract_category(soup)
            }

            # Calculate lengths
            if data['title']:
                data['title_length'] = len(data['title'])

            if data['meta_description']:
                data['meta_description_length'] = len(data['meta_description'])

            # Extract H1 tags
            h1_tags = soup.find_all('h1')
            data['h1_count'] = len(h1_tags)
            data['h1_content'] = [h1.get_text(strip=True) for h1 in h1_tags]

            # Extract H2 tags
            h2_tags = soup.find_all('h2')
            data['h2_count'] = len(h2_tags)

            # Extract image data
            images = soup.find_all('img')
            data['total_images'] = len(images)
            data['images_without_alt'] = sum(1 for img in images if not img.get('alt'))

            # Extract content word count
            data['content_word_count'] = self._extract_word_count(soup)

            return data

        except Exception as e:
            print(f"Error scraping {url}: {str(e)}")
            return None

    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract page title"""
        title_tag = soup.find('title')
        return title_tag.get_text(strip=True) if title_tag else ''

    def _extract_meta_description(self, soup: BeautifulSoup) -> str:
        """Extract meta description"""
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        return meta_desc.get('content', '') if meta_desc else ''

    def _extract_price(self, soup: BeautifulSoup) -> str:
        """Extract product price"""
        # Try multiple selectors for price
        price_selectors = [
            'span.prc',
            'span.-b.-ltr.-tal.-fs24',
            'div.-pnl.-prom span'
        ]

        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                return price_elem.get_text(strip=True)

        return 'N/A'

    def _extract_category(self, soup: BeautifulSoup) -> str:
        """Extract product category"""
        # Try breadcrumb navigation
        breadcrumbs = soup.select('ol.-pts a')
        if len(breadcrumbs) >= 2:
            # Get the last relevant breadcrumb (usually subcategory)
            return breadcrumbs[-1].get_text(strip=True)

        return 'N/A'

    def _extract_word_count(self, soup: BeautifulSoup) -> int:
        """Extract word count from product description"""
        # Try to find product description section
        description_selectors = [
            'div.markup.-mhm',
            'div.-ptm',
            'article.markup'
        ]

        text_content = ''
        for selector in description_selectors:
            desc_elem = soup.select_one(selector)
            if desc_elem:
                text_content += desc_elem.get_text(separator=' ', strip=True)

        # Count words
        words = text_content.split()
        return len(words)
