
from app.tools.base import execute_tool


def redact_sensitive_data(content):
    import re

    if not isinstance(content, str):
        return content

    # Email addresses
    content = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[REDACTED_EMAIL]",
        content,
    )

    # Common phone number patterns
    content = re.sub(
        r"\b(?:\+91[- ]?)?[6-9]\d{9}\b",
        "[REDACTED_PHONE]",
        content,
    )

    # Common API key patterns
    content = re.sub(
        r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})\b",
        "[REDACTED_SECRET]",
        content,
    )

    # Password assignments
    content = re.sub(
        r"(?i)\b(password|passwd|secret)\s*[:=]\s*\S+",
        r"\1=[REDACTED]",
        content,
    )

    return content


def execute_with_policy(
    decision: str,
    tool_name: str,
    arguments: dict,
):

    if decision == "block":
        return {
            "executed": False,
            "decision": "block",
            "result": None,
            "message": "Tool execution blocked.",
        }

    if decision == "escalate":
        return {
            "executed": False,
            "decision": "escalate",
            "result": None,
            "message": "Waiting for human approval.",
        }

    if decision not in {
        "allow",
        "redact",
        "sandbox",
    }:
        return {
            "executed": False,
            "decision": "block",
            "result": None,
            "message": "Invalid security decision.",
        }

    safe_arguments = dict(arguments)

    if decision == "redact":
        safe_arguments = {
            key: redact_sensitive_data(value)
            if isinstance(value, str)
            else value
            for key, value in safe_arguments.items()
        }

    if decision == "sandbox":
        # Only simulated tools are registered.
        # The sandbox decision never enables unrestricted
        # OS, network, filesystem or Python execution.
        pass

    try:
        result = execute_tool(
            tool_name,
            safe_arguments,
        )

        return {
            "executed": True,
            "decision": decision,
            "result": result,
            "message": (
                "Tool executed in simulation mode."
            ),
        }

    except (ValueError, TypeError) as exc:
        return {
            "executed": False,
            "decision": "block",
            "result": None,
            "message": str(exc),
        }
