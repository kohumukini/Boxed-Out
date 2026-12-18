# Tech Stack: Truck GeoMapper

## Frontend
- TypeScript, React, Tailwind CSS
- Leaflet via React-Leaflet

## Backend
- Python 3.14, FastAPI, Uvicorn
- Pydantic v2, `pydantic-settings` for configuration
- SQLAlchemy (synchronous)
- Alembic for database migrations
- `uv` for dependencies

## Tooling
- `ruff` for linting and formatting
- `mypy` for type checking
- `pytest` for tests, `httpx` for API test requests

## Database
- Local PostgreSQL 18 in Docker Compose
<!-- Deferred (see DEFER.md): vector search
- `pgvector`
-->

<!-- Deferred (see DEFER.md): AI and RAG
## AI and RAG
- Hugging Face Inference API for embeddings
- Groq API for briefings
-->

## External APIs
- Routing (not yet chosen). Verified truck-capable candidates:
  - OpenRouteService, `driving-hgv` profile
  - Self-hosted Valhalla, `truck` costing
<!-- Mapbox Directions was listed earlier. Its truck profile support has not been verified, so it is not a candidate until checked. -->

## Environment
- Dev Container with Docker Compose
- `.env` files for keys, never committed
- Deployment host: not yet chosen
