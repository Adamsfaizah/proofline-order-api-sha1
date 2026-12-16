# Order Management API — Proofline assessment project

A small FastAPI service for managing customer orders. This synthetic project is intended for evaluating Proofline's GitHub pull-request review workflow. It is not production-ready and has not been deployed.


## Features
- Create, retrieve, list, and cancel customer orders.
- SQLAlchemy persistence with SQLite locally or PostgreSQL when `DATABASE_URL` is set.
- Dockerfile and Docker Compose configuration.
- Illustrative Terraform for an AWS ECS task role and task definition.
- Automated API tests.

## Run locally
Requires Python 3.11+.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

By default, the app uses a local SQLite database at `./orders.db`.

## Run with Docker
```bash
docker compose up --build
```

The API is available at http://localhost:8000. Docker Compose starts PostgreSQL and the API.

## Run tests
```bash
pip install -r requirements-dev.txt
pytest
```

## API endpoints
- `GET /health` — liveness check.
- `POST /orders` — create an order.
- `GET /orders` — list orders.
- `GET /orders/{order_id}` — retrieve an order.
- `POST /orders/{order_id}/cancel` — cancel an order.

## Infrastructure note
`infra/main.tf` is illustrative. It does not create a complete deployable environment: networking, cluster, service, database, secrets, and state backend are intentionally omitted. Do not apply it to an AWS account as-is.

## Assessment note
Create a pull request with a focused code change to trigger Proofline. Evaluate the actual findings. Do not describe this synthetic project as a real customer system or claim it has been deployed.
