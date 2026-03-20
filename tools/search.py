import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def web_search(query: str):
    print(f"[SEARCH] Query: {query}")

    response = client.search(
        query=query,
        max_results=5
    )

    results = []

    for r in response["results"]:
        results.append({
            "url": r["url"],
            "content": r.get("content", "")
        })

    print(f"[SEARCH] Found {len(results)} results")

    return results