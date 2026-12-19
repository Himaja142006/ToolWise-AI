import os

from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables
load_dotenv()


def web_search(query: str):
    """
    Search the internet using Tavily
    and return relevant search results.
    """

    # Get the Tavily API key
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError("Tavily API key not found.")

    # Create Tavily client
    client = TavilyClient(api_key=api_key)

    # Perform web search
    response = client.search(
        query=query,
        max_results=5
    )

    # Extract useful information
    results = []

    for result in response["results"]:

        results.append({
            "title": result["title"],
            "url": result["url"],
            "content": result["content"]
        })

    return results

