# backend/tools/web_search.py -- DuckDuckGo web search tool
# backend/tools/web_search.py
from ddgs import DDGS

def duckduckgo_search(query: str, max_results: int = 5):
    """
    Performs a DuckDuckGo search and returns list of results.
    """
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append({
                "title": r["title"],
                "body": r["body"],
                "href": r["href"]
            })
    return results
