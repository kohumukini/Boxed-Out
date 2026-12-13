# Boxed Out

A pre-trip route planner for commercial truck drivers that flags reported restrictions along a route.

> [!IMPORTANT]
> Boxed Out does not determine legal compliance. Results cover only the data it retrieved, which may be incomplete or out of date. The driver must verify the route.

## Status

Early development (Step 1: foundation). There is no runnable app yet. See the [roadmap](plan/ROADMAP.md).

## Setup

Requires Docker and VS Code with the Dev Containers extension. Open the folder and choose **Reopen in Container**. This provides Python, `uv`, Node and Postgres with `pgvector`.

Install the backend dependencies:

```bash
cd backend && uv sync
```

## Documentation

- [Requirements](plan/REQUIREMENTS.md)
- [Architecture](plan/ARCHITECTURE.md)
- [Tech stack](plan/tech-stack.md)
- [Current work](plan/CURRENT.md)
- [Decisions](DECISIONS.md)
- [Learning goals](plan/LEARNING_GOALS.md)
