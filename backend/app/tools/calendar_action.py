
from app.tools.base import register_tool


DEMO_EVENTS = []


@register_tool("calendar_action")
def calendar_action(arguments: dict):

    action = arguments.get("action")
    title = arguments.get("title")

    if action != "create":
        raise ValueError("Only demo create action is supported")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Event title is required")

    event = {
        "title": title,
        "status": "simulated",
    }

    DEMO_EVENTS.append(event)

    return {
        "success": True,
        "event": event,
        "message": "Calendar event simulated only",
    }
