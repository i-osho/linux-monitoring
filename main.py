from fastapi import FastAPI
from app.monitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_uptime
)

app = FastAPI(title="Linux Server Monitoring API")

@app.get("/")
def root():
    return {"status": "Linux Server Monitoring API running"}

@app.get("/metrics")
def get_all_metrics():
    return {
        "cpu_usage_percent": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage(),
        "uptime_seconds": get_uptime()
    }

@app.get("/metrics/cpu")
def cpu_metrics():
    return {"cpu_usage_percent": get_cpu_usage()}

@app.get("/metrics/memory")
def memory_metrics():
    return get_memory_usage()

@app.get("/metrics/disk")
def disk_metrics():
    return get_disk_usage()

@app.get("/metrics/uptime")
def uptime_metrics():
    return {"uptime_seconds": get_uptime()}
