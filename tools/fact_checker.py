import requests
import os
from langchain.tools import tool

@tool("Google Fact Check Tool")
def fact_check(query: str) -> str:
    """Queries the Google Fact Check API to find known fact-checks for a specific claim."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "Fact Check API key missing. Rely on logical analysis instead."
    
    url = f"https://factchecktools.googleapis.com/v1alpha1/claims:search?query={query}&key={api_key}"
    try:
        response = requests.get(url).json()
        if 'claims' in response:
            results = []
            for claim in response['claims'][:2]: # Get top 2 results to save tokens
                review = claim['claimReview'][0]
                results.append(f"Claim: {claim['text']} | Rating: {review['textualRating']}")
            return " | ".join(results)
        return "No known fact checks found for this claim."
    except Exception as e:
        return f"Error connecting to Fact Check API: {str(e)}"