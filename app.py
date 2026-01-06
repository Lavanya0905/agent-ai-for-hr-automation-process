from fastapi import FastAPI
import random
import time
from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)
from starlette.responses import Response

app = FastAPI(title="Sample Service with Metrics")

# Prometheus metrics
REQUEST_COUNT = Counter("service_requests_total", "Total requests to /work")
ERROR_COUNT = Counter("service_errors_total", "Total failed requests")
CPU_GAUGE = Gauge("service_cpu_usage_percent", "Simulated CPU usage percent")
LATENCY_HIST = Histogram("service_latency_ms", "Simulated latency in ms")


@app.get("/work")
def do_work(fail: bool = False):
    """
    Simulate a real endpoint. Sometimes we call this to generate load.
    """
    start = time.time()

    # simulate random work
    work_time = random.uniform(0.05, 0.8)
    time.sleep(work_time)

    REQUEST_COUNT.inc()

    if fail:
        ERROR_COUNT.inc()
        latency_ms = (time.time() - start) * 1000
        LATENCY_HIST.observe(latency_ms)
        return {"status": "error", "message": "simulated failure"}

    latency_ms = (time.time() - start) * 1000
    LATENCY_HIST.observe(latency_ms)

    # simulate CPU usage as a function of work_time
    cpu = min(100.0, 20.0 + work_time * 100)
    CPU_GAUGE.set(cpu)

    return {"status": "ok", "latency_ms": round(latency_ms, 1), "cpu": round(cpu, 1)}


@app.get("/metrics")
def metrics():
    """
    Prometheus scrapes this endpoint.
    """
    data = generate_latest()
    return Response(content=data, media_type=CONTENT_TYPE_LATEST)
