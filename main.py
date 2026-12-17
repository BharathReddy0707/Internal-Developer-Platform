from datetime import datetime
from typing import List
from fastapi import FastAPI, HTTPException
from models import (
    DeploymentStatus,
    DeploymentUpdate,
    HealthCheckLog,
    ServiceRegister,
    ServiceResponse,
)

app = FastAPI(
    title="Internal Developer Platform (IDP) API",
    description="Service catalog, GitHub repository registry, deployment tracker, and health/log monitor.",
    version="1.0.0",
)

services_db: List[dict] = []
service_counter = 1


def _find_service(service_id: int) -> dict:
    for svc in services_db:
        if svc["id"] == service_id:
            return svc
    raise HTTPException(status_code=404, detail="Service not found")


@app.get("/")
def root():
    return {"message": "Welcome to Internal Developer Platform API"}


@app.post("/api/services", response_model=ServiceResponse, status_code=201)
def register_service(payload: ServiceRegister):
    """Developer registers a service and connects its GitHub repository."""
    global service_counter
    now = datetime.utcnow()
    timestamp_str = now.strftime("%Y-%m-%d %H:%M:%S UTC")

    service = {
        "id": service_counter,
        "name": payload.name,
        "owner": payload.owner,
        "github_repo": payload.github_repo,
        "environment": payload.environment,
        "description": payload.description,
        "latest_version": None,
        "deployment_status": DeploymentStatus.PENDING,
        "health_status": "Healthy",
        "last_latency_ms": None,
        "recent_logs": [f"[{timestamp_str}] Service '{payload.name}' registered with repo {payload.github_repo}"],
        "registered_at": now,
        "updated_at": now,
    }
    services_db.append(service)
    service_counter += 1
    return service


@app.get("/api/services", response_model=List[ServiceResponse])
def list_services():
    """List all registered developer services in the catalog."""
    return services_db


@app.get("/api/services/{service_id}", response_model=ServiceResponse)
def get_service(service_id: int):
    """Get full details, deployment state, and health status of a service."""
    return _find_service(service_id)


@app.post("/api/services/{service_id}/deployments", response_model=ServiceResponse)
def update_deployment(service_id: int, payload: DeploymentUpdate):
    """Record build/deployment status and version for a service."""
    svc = _find_service(service_id)
    now = datetime.utcnow()
    timestamp_str = now.strftime("%Y-%m-%d %H:%M:%S UTC")

    svc["latest_version"] = payload.version
    svc["deployment_status"] = payload.status
    svc["updated_at"] = now
    log_line = f"[{timestamp_str}] [DEPLOY {payload.status.value}] {payload.version}: {payload.log_message}"
    svc["recent_logs"].append(log_line)
    svc["recent_logs"] = svc["recent_logs"][-20:]
    return svc


@app.post("/api/services/{service_id}/health", response_model=ServiceResponse)
def record_health_check(service_id: int, payload: HealthCheckLog):
    """Record application health check, latency, and log entry."""
    svc = _find_service(service_id)
    now = datetime.utcnow()
    timestamp_str = now.strftime("%Y-%m-%d %H:%M:%S UTC")

    svc["health_status"] = payload.health_status
    svc["last_latency_ms"] = payload.latency_ms
    svc["updated_at"] = now
    log_line = (
        f"[{timestamp_str}] [HEALTH {payload.health_status.value} | {payload.latency_ms}ms] {payload.log_entry}"
    )
    svc["recent_logs"].append(log_line)
    svc["recent_logs"] = svc["recent_logs"][-20:]
    return svc


@app.get("/api/services/{service_id}/logs")
def get_service_logs(service_id: int):
    """Fetch recent deployment and health logs for a service."""
    svc = _find_service(service_id)
    return {
        "service_id": svc["id"],
        "service_name": svc["name"],
        "health_status": svc["health_status"],
        "deployment_status": svc["deployment_status"],
        "logs": svc["recent_logs"],
    }
