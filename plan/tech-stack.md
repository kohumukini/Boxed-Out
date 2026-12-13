# Tech Stack: Truck GeoMapper

## Frontend
- TypeScript, React, Tailwind CSS
- Leaflet via React-Leaflet

## Backend
- Python 3.14, FastAPI, Uvicorn
- Pydantic v2
- SQLAlchemy (synchronous)
- `uv` for dependencies

## Database
- Local PostgreSQL 18 with `pgvector`

## AI and RAG
- Hugging Face Inference API for embeddings
- Groq API for briefings

## External APIs
- Routing: OpenRouteService or Mapbox Directions (not yet chosen)

## Environment
- Dev Container with Docker Compose
- `.env` files for keys, never committed
- Deployment host: not yet chosen
