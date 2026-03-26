import os
import requests
from crewai.tools import tool

TRUSTED_SOURCES = [
    "gov", "who", "cdc", "nhs", "med", 
    "hospital", "clinic", "university", "registry"
]

@tool("Registry Cross-Check API")
def check_fact(claim: str) -> str:
    """Searches official registries for the certificate ID or medical practitioner claim."""
    key = os.getenv("GOOGLE_FACT_CHECK_API_KEY")
    if not key:
        return "Error: GOOGLE_FACT_CHECK_API_KEY is not set. Cannot access registry databases."
        
    url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
    params = {"query": claim, "key": key, "languageCode": "en"}
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        claims = data.get("claims", [])
        if not claims:
            return "No registry matches found for this document or ID."
            
        results = []
        for c in claims[:3]:
            review = c.get("claimReview", [{}])[0]
            publisher = review.get("publisher", {})
            source_name = publisher.get("name", "Unknown Authority")
            rating = review.get("textualRating", "Unknown")
            text = c.get("text", "")
            
            # Check if it's a trusted source
            source_site = publisher.get("site", "")
            is_trusted = any(
                trusted in source_site.lower() or trusted in source_name.lower()
                for trusted in TRUSTED_SOURCES
            )
            trusted_mark = "✅ Official Registry" if is_trusted else "⚠️ Unverified Database"
            
            results.append(f"Recorded Data: {text} | Status per {source_name} ({trusted_mark}): {rating}")
        return "\n\n".join(results)
    except Exception as e:
        return f"Error verifying document across registries: {str(e)}"