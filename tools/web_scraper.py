import requests
from bs4 import BeautifulSoup

def scrape_article(url: str) -> dict:
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.find("title")
        title_text = title.get_text() if title else "No title found"

        paragraphs = soup.find_all("p")
        content = " ".join([p.get_text() for p in paragraphs[:15]])

        return {
            "success": True,
            "title": title_text,
            "content": content[:3000]
        }
    except Exception as e:
        return {"success": False, "error": str(e)}