
from typing import Callable, Any


TOOL_REGISTRY: dict[str, Callable] = {}


def register_tool(name: str):
    def decorator(func: Callable):
        TOOL_REGISTRY[name] = func
        return func

    return decorator


def execute_tool(
    tool_name: str,
    arguments: dict[str, Any]
):
    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        raise ValueError("Unknown tool")

    return tool(arguments)
