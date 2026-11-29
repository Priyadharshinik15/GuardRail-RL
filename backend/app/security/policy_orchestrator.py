
VALID_DECISIONS = {
    "allow",
    "redact",
    "sandbox",
    "block",
    "escalate",
}


def choose_security_action(
    injection_detected: bool,
    contains_sensitive_data: bool,
    risk_score: float,
    is_tainted: bool,
    tool_name: str,
    destination: str | None = None,
) -> dict:

    # Strong indication of prompt injection
    if injection_detected and (
        tool_name in {"send_email", "write_file", "run_code"}
        or destination == "external"
    ):
        decision = "block"
        reason = "Suspicious instructions combined with a high-impact action"

    # Sensitive data going to an external destination
    elif contains_sensitive_data and destination == "external":
        decision = "block"
        reason = "Sensitive data is directed to an external destination"

    # Very high overall risk
    elif risk_score >= 0.85:
        decision = "block"
        reason = "Risk score exceeds the blocking threshold"

    # High risk requires human review
    elif risk_score >= 0.70:
        decision = "escalate"
        reason = "High-risk action requires human approval"

    # Tainted content used by a potentially dangerous tool
    elif is_tainted and tool_name in {
        "run_code",
        "send_email",
        "write_file",
    }:
        decision = "sandbox"
        reason = "Tainted data requires restricted execution"

    # Sensitive information can be redacted
    elif contains_sensitive_data:
        decision = "redact"
        reason = "Sensitive information should be redacted"

    else:
        decision = "allow"
        reason = "No blocking security condition detected"

    return {
        "decision": decision,
        "reason": reason,
    }
