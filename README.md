# Internal Developer Platform (IDP) API

A Python FastAPI backend service for registering developer services, linking GitHub repositories, tracking build/deployment status, and monitoring application health and logs.

## Key Features
1. **Register Service** – Developers register internal services/projects with ownership and environment details.
2. **Connect GitHub Repository** – Links each registered service to its source GitHub repository URL.
3. **Track Build & Deployment Status** – Records version releases, deployment states (`Pending`, `Building`, `Deployed`, `Failed`), and deploy logs.
4. **Monitor Health & Logs** – Tracks application health (`Healthy`, `Degraded`, `Down`), response latency (`ms`), and recent log entries.

## Architecture & Flow
- **Service Catalog (`models.py` & `main.py`)**: Central registry storing service metadata, repository link, current deployment state, and health/log history.
- **Deployment & Monitoring Endpoints**: Dedicated REST endpoints update deployment versions/states and append structured health/deployment log lines.

## Tech Stack
- **Python 3**
- **FastAPI**
- **Pydantic**
- **Uvicorn**

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check / welcome message |
| `POST` | `/api/services` | Register a service and connect its GitHub repository |
| `GET` | `/api/services` | List all services in the developer catalog |
| `GET` | `/api/services/{service_id}` | View service details, deployment status, and health state |
| `POST` | `/api/services/{service_id}/deployments` | Update build/deployment status and version |
| `POST` | `/api/services/{service_id}/health` | Record health check status, latency, and log message |
| `GET` | `/api/services/{service_id}/logs` | Retrieve recent deployment and health logs |

## How to Run Locally
```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn main:app --reload
