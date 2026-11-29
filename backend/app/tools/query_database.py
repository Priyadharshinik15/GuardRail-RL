
from app.tools.base import register_tool


DEMO_RECORDS = [
    {"id": 1, "name": "Demo User", "department": "AI"},
    {"id": 2, "name": "Test User", "department": "Engineering"},
]


@register_tool("query_database")
def query_database(arguments: dict):

    # Only allow fixed, predefined demo queries.
    query_type = arguments.get("query_type", "all")

    if query_type == "all":
        return {"records": DEMO_RECORDS}

    if query_type == "count":
        return {"count": len(DEMO_RECORDS)}

    raise ValueError("Unsupported demo query")
