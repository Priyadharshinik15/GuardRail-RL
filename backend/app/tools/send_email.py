
from app.tools.base import register_tool


DEMO_EMAILS = []


@register_tool("send_email")
def send_email(arguments: dict):

    recipient = arguments.get("recipient")
    subject = arguments.get("subject")
    body = arguments.get("body")

    if not all(
        isinstance(value, str) and value.strip()
        for value in [recipient, subject, body]
    ):
        raise ValueError("Recipient, subject and body are required")

    email = {
        "recipient": recipient,
        "subject": subject,
        "body": body,
        "status": "simulated",
    }

    DEMO_EMAILS.append(email)

    return {
        "success": True,
        "message": "Email saved in simulation only",
        "email": email,
    }
