# Boxed Out

A pre-trip route planner for commercial truck drivers that flags reported restrictions along a route.

> [!IMPORTANT]
> Boxed Out does not determine legal compliance. Results cover only the data it retrieved, which may be incomplete or out of date. The driver must verify the route.

## Status

Early development (Step 1: foundation). The backend API runs and answers a health check; there is no database connection or frontend yet. See the [roadmap](plan/ROADMAP.md).

## Setup

Requires Docker and VS Code with the Dev Containers extension. Open the folder and choose **Reopen in Container**. This provides Python, `uv`, Node and Postgres with `pgvector`.

Install the backend dependencies:

```bash
cd backend && uv sync
```

## Run the backend

```bash
cd backend && uv run uvicorn main:app --reload --port 8000
```

`GET http://localhost:8000/health` returns `{"status": "ok"}`. Interactive API docs are at `http://localhost:8000/docs`.

## Test and check the backend

```bash
cd backend
uv run pytest          # tests
uv run ruff check .    # lint
uv run mypy .          # strict type check
```

## Documentation

- [Requirements](plan/REQUIREMENTS.md)
- [Architecture](plan/ARCHITECTURE.md)
- [Tech stack](plan/tech-stack.md)
- [Current work](plan/CURRENT.md)
- [Decisions](DECISIONS.md)
- [Deferred work](DEFER.md)
- [Learning goals](plan/LEARNING_GOALS.md)
