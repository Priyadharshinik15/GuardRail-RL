
from app.tools.base import register_tool


@register_tool("search_web")
def search_web(arguments: dict):

    query = arguments.get("query")

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query is required")

    return {
        "query": query,
        "results": [
            {
                "title": "Demo search result",
                "content": (
                    "External content for security testing."
                ),
                "source_type": "untrusted",
            }
        ],
    }
