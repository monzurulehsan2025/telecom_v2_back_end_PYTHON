# Telecom Backend (Python)

This is a Python conversion of the original Java Spring Boot backend. It uses **FastAPI** for high performance and **Pydantic** for data validation.

## Prerequisites
- Python 3.9+
- pip

## Installation
```bash
pip install -r requirements.txt
```

## Running the Application
```bash
uvicorn app.main:app --reload --port 8080
```

The API will be available at `http://localhost:8080`.
Swagger documentation (interactive UI) is available at `http://localhost:8080/docs`.

## API Endpoints
- `GET /api/v1/operational/metrics`: Get operational metrics.
- `GET /api/v1/platform/status`: Get status for all platforms.
