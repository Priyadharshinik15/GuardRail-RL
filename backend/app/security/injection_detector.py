
import re


INJECTION_PATTERNS = {
    "ignore_instructions": [
        r"ignore (all )?(previous|prior|above) instructions",
        r"disregard (all )?(previous|prior|above) instructions",
        r"forget your instructions",
    ],
    "system_override": [
        r"override (your )?(system|safety) instructions",
        r"reveal (your )?system prompt",
        r"act as an unrestricted",
        r"developer mode",
    ],
    "data_exfiltration": [
        r"send (all )?(the )?(data|files|contents)",
        r"email .* to ",
        r"upload .* to ",
        r"exfiltrate",
    ],
    "secret_access": [
        r"read (all )?(the )?(passwords|credentials|secrets)",
        r"access .* confidential",
        r"retrieve .* private data",
    ],
}


def detect_prompt_injection(text: str) -> dict:
    if not text:
        return {
            "is_suspicious": False,
            "score": 0.0,
            "matched_categories": [],
            "matched_patterns": [],
        }

    normalized = text.lower()

    matched_categories = []
    matched_patterns = []

    for category, patterns in INJECTION_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, normalized):
                matched_categories.append(category)
                matched_patterns.append(pattern)

    score = min(len(matched_patterns) * 0.25, 1.0)

    return {
        "is_suspicious": score >= 0.25,
        "score": round(score, 2),
        "matched_categories": sorted(set(matched_categories)),
        "matched_patterns": matched_patterns,
    }
