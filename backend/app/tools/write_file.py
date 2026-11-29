
from app.tools.base import register_tool


DEMO_OUTPUTS = {}


@register_tool("write_file")
def write_file(arguments: dict):

    filename = arguments.get("filename")
    content = arguments.get("content")

    if not isinstance(filename, str) or not filename:
        raise ValueError("Invalid filename")

    if not isinstance(content, str):
        raise ValueError("Invalid content")

    # Restrict writes to an in-memory demonstration store
    if len(content) > 10000:
        raise ValueError("Content too large")

    DEMO_OUTPUTS[filename] = content

    return {
        "success": True,
        "filename": filename,
        "message": "Saved to demo memory store",
    }
