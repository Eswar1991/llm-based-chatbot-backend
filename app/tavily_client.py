from tavily import TavilyClient
from app.config import TAVILY_API_KEY

def search_web(query: str):
    if not TAVILY_API_KEY:
        return []

    client = TavilyClient(api_key=TAVILY_API_KEY)
    response = client.search(query=query, max_results=3)

    results = response.get("results", [])
    cleaned = []

    for item in results:
        cleaned.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "content": item.get("content", "")[:500]
        })

    return cleaned