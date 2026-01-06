# devops_ai.py
import os
from dotenv import load_dotenv
import openai

# devops_ai.py
def analyze_devops_metrics(
    service_name: str,
    environment: str,
    cpu_usage: float,
    error_rate: float,
    latency_ms: float,
    recent_deploy: bool,
) -> tuple[str, str]:
    """
    Simple offline 'AI' logic – no OpenAI, just rules.
    Returns (summary, recommendation).
    """

    # 1. Build a short summary
    summary_parts = [f"{service_name} in {environment} environment."]

    if cpu_usage > 90:
        summary_parts.append(f"CPU usage is very high at {cpu_usage}%.")
    elif cpu_usage > 70:
        summary_parts.append(f"CPU usage is high at {cpu_usage}%.")
    else:
        summary_parts.append(f"CPU usage is {cpu_usage}%.")

    if error_rate > 5:
        summary_parts.append(f"Error rate is high at {error_rate}%.")
    elif error_rate > 1:
        summary_parts.append(f"Error rate is elevated at {error_rate}%.")

    if latency_ms > 1000:
        summary_parts.append(f"Latency is very high: {latency_ms} ms.")
    elif latency_ms > 500:
        summary_parts.append(f"Latency is high: {latency_ms} ms.")

    if recent_deploy:
        summary_parts.append("There was a recent deployment.")

    summary = " ".join(summary_parts)

    # 2. Decide a simple recommendation
    if error_rate > 5 or cpu_usage > 90:
        recommendation = "Restart the service"
    elif latency_ms > 800:
        recommendation = "Investigate logs first"
    elif cpu_usage > 75:
        recommendation = "Scale up the service"
    else:
        recommendation = "Monitor the service"

    return summary, recommendation
