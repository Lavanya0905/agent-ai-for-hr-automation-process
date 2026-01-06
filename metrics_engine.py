import requests
from typing import Dict
import docker

# When running in docker-compose, Prometheus service name is "prometheus"
PROMETHEUS_BASE = "http://prometheus:9090"


def _prom_query(expr: str) -> float:
    """
    Helper: run a PromQL query and return a single float value (or 0).
    This function NEVER raises – it always returns a number.
    """
    try:
        resp = requests.get(
            f"{PROMETHEUS_BASE}/api/v1/query", params={"query": expr}, timeout=5
        )
        resp.raise_for_status()
        data = resp.json()
        if data.get("status") != "success":
            return 0.0
        result = data.get("data", {}).get("result", [])
        if not result:
            return 0.0
        value = result[0]["value"][1]
        return float(value)
    except Exception as e:
        print(f"[metrics_engine] Prometheus query failed for {expr}: {e}")
        return 0.0


def get_auto_metrics(service_name: str, environment: str) -> Dict:
    """
    Fetch metrics from Prometheus for sample-service.

    If anything fails, we fall back to safe dummy values so the
    /devops/auto-metrics endpoint never returns 500.
    """
    try:
        # CPU from Gauge
        cpu_usage = _prom_query("service_cpu_usage_percent")

        # Error rate = errors / total * 100 over last 5 minutes
        errors = _prom_query("increase(service_errors_total[5m])")
        total = _prom_query("increase(service_requests_total[5m])")
        error_rate = (errors / total * 100.0) if total > 0 else 0.0

        # Latency: 95th percentile over last 5 minutes
        latency_ms = _prom_query(
            "histogram_quantile(0.95, "
            "sum by (le) (rate(service_latency_ms_bucket[5m])))"
        )

        # If Prometheus has no data yet, everything will be 0 – that is OK.
        return {
            "service_name": service_name,
            "environment": environment,
            "cpu_usage": round(cpu_usage, 1),
            "error_rate": round(error_rate, 2),
            "latency_ms": int(latency_ms),
            "recent_deploy": False,
        }

    except Exception as e:
        # FINAL CATCH – never let this function crash
        print(f"[metrics_engine] get_auto_metrics failed, using fallback: {e}")
        return {
            "service_name": service_name,
            "environment": environment,
            "cpu_usage": 35.0,
            "error_rate": 1.2,
            "latency_ms": 420,
            "recent_deploy": False,
        }




def mark_restart(service_name: str, environment: str) -> None:
    """
    Really restart a Docker container using Docker SDK.

    For this demo, we map any service name to the 'sample-service' container,
    but you can extend the mapping later.
    """
    # Map logical service_name -> actual Docker container name
    # For now, we restart 'sample-service' for any input.
    target_container_name = "sample-service"

    try:
        client = docker.from_env()
        container = client.containers.get(target_container_name)
        print(f"[mark_restart] Restarting container '{target_container_name}' "
              f"for service '{service_name}' in '{environment}'...")
        container.restart()
        print(f"[mark_restart] Container '{target_container_name}' restarted successfully.")
    except Exception as e:
        # Log the error so you can see it in backend logs
        print(f"[mark_restart] Failed to restart container '{target_container_name}': {e}")
        # We don't raise further so UI still gets a clean response
