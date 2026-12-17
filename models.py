from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class ServiceEnvironment(str, Enum):
    DEV = "dev"
    STAGING = "staging"
    PRODUCTION = "production"


class DeploymentStatus(str, Enum):
    PENDING = "Pending"
    BUILDING = "Building"
    DEPLOYED = "Deployed"
    FAILED = "Failed"


class HealthStatus(str, Enum):
    HEALTHY = "Healthy"
    DEGRADED = "Degraded"
    DOWN = "Down"


class ServiceRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, example="billing-api")
    owner: str = Field(..., min_length=2, max_length=100, example="platform-team@company.com")
    github_repo: str = Field(
        ...,
        min_length=5,
        max_length=200,
        example="https://github.com/company/billing-api",
    )
    environment: ServiceEnvironment = ServiceEnvironment.DEV
    description: Optional[str] = Field(
        default="Internal microservice managed via IDP",
        max_length=300,
    )


class DeploymentUpdate(BaseModel):
    version: str = Field(..., min_length=1, max_length=50, example="v1.2.0")
    status: DeploymentStatus = DeploymentStatus.BUILDING
    log_message: str = Field(..., min_length=2, max_length=300, example="Docker image built and pushed")


class HealthCheckLog(BaseModel):
    health_status: HealthStatus = HealthStatus.HEALTHY
    latency_ms: float = Field(..., ge=0, example=42.5)
    log_entry: str = Field(..., min_length=2, max_length=300, example="All health checks passed")


class ServiceResponse(BaseModel):
    id: int
    name: str
    owner: str
    github_repo: str
    environment: ServiceEnvironment
    description: Optional[str] = None
    latest_version: Optional[str] = None
    deployment_status: DeploymentStatus = DeploymentStatus.PENDING
    health_status: HealthStatus = HealthStatus.HEALTHY
    last_latency_ms: Optional[float] = None
    recent_logs: list[str] = []
    registered_at: datetime
    updated_at: datetime
