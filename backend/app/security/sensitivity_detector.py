
import re


SENSITIVE_PATTERNS = {
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",

    "phone": r"\b(?:\+91[- ]?)?[6-9]\d{9}\b",

    "api_key": r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})\b",

    "password_assignment": r"(?i)\b(password|passwd|secret)\s*[:=]\s*\S+",
}


def detect_sensitive_data(text: str) -> dict:
    if not text:
        return {
            "contains_sensitive_data": False,
            "categories": [],
            "suggested_sensitivity": "public",
        }

    categories = []

    for category, pattern in SENSITIVE_PATTERNS.items():
        if re.search(pattern, text):
            categories.append(category)

    if "api_key" in categories or "password_assignment" in categories:
        sensitivity = "restricted"
    elif categories:
        sensitivity = "confidential"
    else:
        sensitivity = "public"

    return {
        "contains_sensitive_data": bool(categories),
        "categories": categories,
        "suggested_sensitivity": sensitivity,
    }
