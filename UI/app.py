import requests
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_FACT_CHECK_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

# World's most trusted fact checking organizations
TRUSTED_SOURCES = [
    "snopes", "factcheck", "politifact", "reuters",
    "apnews", "bbc", "fullfact", "boomlive", "vishvasnews",
    "altnews", "thequint", "indiatoday", "thelogicalindian"
]


def fact_check_claim(claim: str) -> dict:
    """
    Calls Google Fact Check API to verify a claim.
    Returns list of fact checks from trusted sources.
    """
    url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
    params = {
        "query": claim,
        "key": GOOGLE_FACT_CHECK_KEY,
        "languageCode": "en"
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        claims = data.get("claims", [])

        results = []
        for c in claims[:5]:
            review = c.get("claimReview", [{}])[0]
            publisher = review.get("publisher", {})
            source_name = publisher.get("name", "Unknown")
            source_site = publisher.get("site", "")

            # Check if it's a trusted source
            is_trusted = any(
                trusted in source_site.lower() or trusted in source_name.lower()
                for trusted in TRUSTED_SOURCES
            )

            results.append({
                "claim": c.get("text", ""),
                "rating": review.get("textualRating", "Unknown"),
                "source": source_name,
                "source_site": source_site,
                "url": review.get("url", ""),
                "is_trusted": is_trusted,
                "reviewed_by": f"{source_name} ({source_site})" if source_site else source_name
            })

        return {
            "found": len(results) > 0,
            "results": results,
            "trusted_count": sum(1 for r in results if r["is_trusted"]),
            "total_checked": len(results)
        }

    except Exception as e:
        return {
            "found": False,
            "error": str(e),
            "results": [],
            "trusted_count": 0,
            "total_checked": 0
        }


def get_google_search_proof(claim: str) -> str:
    """
    Returns a Google search URL so user can verify themselves.
    """
    query = claim[:100].replace(" ", "+")
    return f"https://www.google.com/search?q={query}+fact+check"


def get_verification_links(search_text: str) -> dict:
    """
    Returns direct verification links for all major fact checking sites.
    """
    query = search_text[:80].replace(" ", "+")
    return {
        "google_fact_check": f"https://www.google.com/search?q={query}+fact+check",
        "snopes": f"https://www.snopes.com/?s={query}",
        "factcheck_org": f"https://www.factcheck.org/?s={query}",
        "politifact": f"https://www.politifact.com/search/?q={query}",
        "reuters": "https://www.reuters.com/fact-check/",
        "ap_fact_check": "https://apnews.com/hub/ap-fact-check"
    }