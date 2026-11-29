
from app.tools.base import register_tool


@register_tool("run_code")
def run_code(arguments: dict):

    code = arguments.get("code")

    if not isinstance(code, str):
        raise ValueError("Code must be a string")

    if len(code) > 5000:
        raise ValueError("Code exceeds demo size limit")

    # Deliberately simulate execution.
    # No Python code is actually executed.
    return {
        "success": True,
        "execution_mode": "simulation",
        "code_length": len(code),
        "message": "Code received; actual execution disabled.",
    }
