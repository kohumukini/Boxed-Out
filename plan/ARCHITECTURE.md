# Architecture: Truck GeoMapper

Describes only what is needed now. Add to it when a piece is built.

## Shape

```
frontend/ (React + Leaflet)
    │ REST
backend/  (FastAPI)
    ├── routes/    HTTP endpoints, thin
    ├── services/  business logic and external APIs
    ├── models/    SQLAlchemy models
    ├── core/      logging, config, exceptions
    └── tests/
    │ synchronous SQLAlchemy
PostgreSQL + pgvector (local)
```

Folders are created when they get their first file.

## Request Flow

1. The user submits truck specs and a haul description.
2. The backend gets route geometry from an external routing API.
3. It checks the route against recorded restrictions and retrieved regulation text.
4. An LLM writes a short briefing from those results.
5. The frontend shows the route, the alerts and the briefing.

## Principles

- **Fail hard:** errors surface immediately as descriptive, structured responses.
- **Data coverage, not legal compliance:** every result is limited to the data retrieved, and says so.
