from fastapi import FastAPI
from devops_ai import analyze_devops_metrics
from devops_risk import compute_devops_risk
from devops_log import log_action, read_logs
from devops_models import (
    DevOpsInput,
    DevOpsAnalysis,
    DevOpsActionInput,
    DevOpsActionResult,
    DevOpsLogEntry,
    DevOpsAutoMetrics,
)
from typing import List
from metrics_engine import get_auto_metrics, mark_restart 


app = FastAPI(title="DevOps AI Helper API")

@app.get("/")
def root():
    return {"message": "DevOps AI Helper API is running"}

@app.post("/devops/analyze", response_model=DevOpsAnalysis)
def analyze_devops(input: DevOpsInput):
    summary, recommendation = analyze_devops_metrics(
        service_name=input.service_name,
        environment=input.environment,
        cpu_usage=input.cpu_usage,
        error_rate=input.error_rate,
        latency_ms=input.latency_ms,
        recent_deploy=input.recent_deploy,
    )

    score, level, reason = compute_devops_risk(
        environment=input.environment,
        cpu_usage=input.cpu_usage,
        error_rate=input.error_rate,
        latency_ms=input.latency_ms,
        ai_action=recommendation,
    )

    if level in ("LOW", "MEDIUM"):
        action_required = "AUTO_EXECUTE"
    elif level == "HIGH":
        action_required = "WAITING_APPROVAL"
    else:
        action_required = "BLOCKED"

    return DevOpsAnalysis(
        summary=summary,
        ai_recommendation=recommendation + f" (Reason: {reason})",
        risk_score=score,
        risk_level=level,
        action_required=action_required,
    )



@app.post("/devops/action", response_model=DevOpsActionResult)
def perform_action(action_input: DevOpsActionInput):
    service = action_input.service_name
    env = action_input.environment.lower()
    action = action_input.action.lower()

    if action == "restart":
        executed_action = "restart"
        msg = f"Simulated restart of {service} in {env} environment."
    elif action == "scale":
        executed_action = "scale"
        msg = f"Simulated scaling up of {service} in {env} environment."
    elif action in ("investigate", "investigate_logs", "logs"):
        executed_action = "investigate"
        msg = f"Simulated log investigation for {service} in {env} environment."
    elif action == "auto":
        executed_action = "auto_investigate"
        msg = (
            f"Auto mode: chose to investigate logs first for {service} "
            f"in {env} environment as the safest default action."
        )
    else:
        executed_action = "none"
        msg = (
            f"Unknown action '{action}'. No operation performed for "
            f"{service} in {env} environment."
        )

    status = "SUCCESS" if executed_action != "none" else "FAILED"

    # 🔹 If restart was successful, mark service as "just restarted"
    if executed_action == "restart" and status == "SUCCESS":
        mark_restart(service_name=service, environment=env)

    # Log the action
    log_action(
        service_name=service,
        environment=env,
        action=executed_action,
        status=status,
        message=msg,
    )

    return DevOpsActionResult(
        status=status,
        message=msg,
        executed_action=executed_action,
    )



@app.get("/devops/logs", response_model=List[DevOpsLogEntry])
def get_logs(limit: int = 20):
    entries = read_logs(limit)
    return [DevOpsLogEntry(**e) for e in entries]
@app.get("/devops/auto-metrics", response_model=DevOpsAutoMetrics)
def auto_metrics(service_name: str, environment: str):
    """
    Return automatically generated live metrics for a given service + environment.
    This replaces manual metric entry for the intermediate version.
    """
    metrics = get_auto_metrics(service_name, environment)
    return DevOpsAutoMetrics(**metrics)

