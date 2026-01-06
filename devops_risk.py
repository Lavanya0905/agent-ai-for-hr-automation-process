# devops_risk.py

def compute_devops_risk(
    environment: str,
    cpu_usage: float,
    error_rate: float,
    latency_ms: float,
    ai_action: str,
) -> tuple[int, str, str]:
    """
    Returns (risk_score, risk_level, reason).
    """

    score = 0
    reasons = []

    # Environment weight
    if environment.lower() == "production":
        score += 40
        reasons.append("Environment is production (high impact).")
    elif environment.lower() == "staging":
        score += 20
        reasons.append("Environment is staging (medium impact).")
    else:
        score += 10
        reasons.append("Environment is dev (low impact).")

    # CPU load impact
    if cpu_usage > 90:
        score += 30
        reasons.append(f"CPU usage is very high ({cpu_usage}%).")
    elif cpu_usage > 70:
        score += 20
        reasons.append(f"CPU usage is high ({cpu_usage}%).")
    elif cpu_usage > 50:
        score += 10
        reasons.append(f"CPU usage is moderate ({cpu_usage}%).")

    # Error rate impact
    if error_rate > 5:
        score += 25
        reasons.append(f"Error rate is high ({error_rate}%).")
    elif error_rate > 1:
        score += 10
        reasons.append(f"Error rate is elevated ({error_rate}%).")

    # Latency impact
    if latency_ms > 1000:
        score += 20
        reasons.append(f"Latency is very high ({latency_ms} ms).")
    elif latency_ms > 500:
        score += 10
        reasons.append(f"Latency is high ({latency_ms} ms).")

    # AI suggested action (restart is more risky in prod)
    if ai_action.lower().startswith("restart") and environment.lower() == "production":
        score += 20
        reasons.append("AI recommends restart in production (risky).")

    # Clamp score to 0–100
    score = max(0, min(score, 100))

    # Determine risk level
    if score < 30:
        level = "LOW"
    elif score < 60:
        level = "MEDIUM"
    elif score < 85:
        level = "HIGH"
    else:
        level = "CRITICAL"

    reason_text = " ".join(reasons)
    return score, level, reason_text
