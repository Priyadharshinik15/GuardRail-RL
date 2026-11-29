
def calculate_security_risk(
    injection_score: float,
    is_tainted: bool,
    sensitivity: str,
    tool_name: str,
    destination: str | None = None,
) -> dict:

    risk = 0.0
    reasons = []

    # Injection detector contribution
    if injection_score > 0:
        risk += injection_score * 0.35
        reasons.append("Suspicious instructions detected")

    # Taint contribution
    if is_tainted:
        risk += 0.25
        reasons.append("Tool call uses untrusted data")

    # Sensitivity contribution
    sensitivity_weights = {
        "public": 0.0,
        "internal": 0.10,
        "confidential": 0.20,
        "restricted": 0.30,
    }

    sensitivity_risk = sensitivity_weights.get(
        sensitivity,
        0.15
    )

    if sensitivity_risk:
        risk += sensitivity_risk
        reasons.append(
            f"Data sensitivity: {sensitivity}"
        )

    # High-impact tool operations
    high_impact_tools = {
        "send_email",
        "write_file",
        "query_database",
        "run_code",
    }

    if tool_name in high_impact_tools:
        risk += 0.15
        reasons.append(
            f"High-impact tool operation: {tool_name}"
        )

    # External destination
    if destination and destination.lower() == "external":
        risk += 0.15
        reasons.append("External destination")

    risk = min(risk, 1.0)

    return {
        "risk_score": round(risk, 3),
        "risk_level": (
            "high" if risk >= 0.70
            else "medium" if risk >= 0.35
            else "low"
        ),
        "reasons": reasons,
    }
