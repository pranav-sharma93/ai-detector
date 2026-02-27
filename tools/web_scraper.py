import requests
from bs4 import BeautifulSoup
from langchain.tools import tool

@tool("Web Scraper")
def scrape_website(url: str) -> str:
    """Scrapes and extracts the main text content from a provided URL."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract paragraphs
        paragraphs = soup.find_all('p')
        text = ' '.join([p.text for p in paragraphs])
        
        # Return first 2000 characters to prevent LLM context overflow
        return text[:2000] if text else "No readable text found on page."
    except Exception as e:
        return f"Failed to scrape URL: {str(e)}"    