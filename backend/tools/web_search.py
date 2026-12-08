
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient(
    api_key=os.environ["TAVILY_API_KEY"]
)


def search_web(query: str) -> list[dict]:
    """
    Recherche des informations sur Internet
    et retourne une liste de résultats.
    """

    response = tavily_client.search(
        query=query,
        search_depth="advanced",
        max_results=5,
        include_raw_content=True
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "content": (
                item.get("raw_content")
                or item.get("content", "")
            )
        })

    return results
