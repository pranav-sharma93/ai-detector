import requests
from bs4 import BeautifulSoup
from crewai.tools import tool

@tool("Article Scraper")
def scrape_article(url: str) -> str:
    """Scrapes the text content and title from a given URL."""
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.find("title")
        title_text = title.get_text() if title else "No title found"
        paragraphs = soup.find_all("p")
        content = " ".join([p.get_text() for p in paragraphs[:15]])
        return f"Title: {title_text}\nContent: {content[:3000]}"
    except Exception as e:
        return f"Error scraping article: {str(e)}"