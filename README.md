# Orbit Rules Worker

A FastAPI-based automation and rules engine that follows Orbit's "Rules Engine Before AI" architecture.

## Features

- FastAPI REST API
- Deterministic Rules Engine
- CRM Event Processing
- PostgreSQL Database
- SQLAlchemy ORM
- Tenant Isolation (tenant_id)
- Audit Logging
- Idempotent Event Processing
- Background Jobs using Celery
- Docker Support
- Unit Tests with Pytest
- Async Processing

## Tech Stack

- Python 3.12+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Celery
- Redis
- Docker
- Pytest

## Project Structure

```
orbit_rules_worker/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── rules/
│   ├── workers/
│   ├── core/
│   └── main.py
│
├── tests/
├── alembic/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Installation

Clone the repository

```bash
git clone <repository-url>
cd orbit_rules_worker
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment

Create `.env`

```
DATABASE_URL=postgresql://postgres:postgres@localhost:5433/orbit
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key
```

## Run Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://localhost:8000
```

Swagger Documentation

```
http://localhost:8000/docs
```

## Run Database Migration

```bash
alembic upgrade head
```

## Start Celery Worker

```bash
celery -A app.workers.celery_app worker --loglevel=info
```

## Run Tests

```bash
pytest
```

## Workflow

```
CRM Event
      │
      ▼
 FastAPI API
      │
      ▼
 Rules Engine
      │
      ▼
Rule Matched?
      │
 ┌────┴────┐
 │         │
Yes       No
 │         │
 ▼         ▼
Action   Ignore
 │
 ▼
Audit Log
 │
 ▼
Response
```

## Main Components

### Event Processor
Receives CRM events and validates incoming payloads.

### Rules Engine
Evaluates deterministic business rules before invoking any AI.

### Action Service
Executes actions like sending notifications or updating CRM data.

### Audit Logger
Stores every rule evaluation and action performed.

### Background Worker
Executes scheduled automation tasks asynchronously using Celery.

### Tenant Isolation
Every request includes `tenant_id` to ensure complete tenant data separation.

### Idempotency
Duplicate events are ignored using unique event identifiers.

## Docker

Build

```bash
docker compose build
```

Run

```bash
docker compose up
```

## Future Enhancements

- AI Integration after Rules Engine
- Rule Builder UI
- Email Notifications
- Webhook Support
- Dashboard