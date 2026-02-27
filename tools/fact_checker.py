import requests
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_FACT_CHECK_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

def fact_check_claim(claim: str) -> dict:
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
        for c in claims[:3]:
            review = c.get("claimReview", [{}])[0]
            results.append({
                "claim": c.get("text", ""),
                "rating": review.get("textualRating", "Unknown"),
                "source": review.get("publisher", {}).get("name", "Unknown"),
                "url": review.get("url", "")
            })
        return {"found": len(results) > 0, "results": results}

    except Exception as e:
        return {"found": False, "error": str(e)}