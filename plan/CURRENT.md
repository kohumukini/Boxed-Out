# Current Implementation: Step 1, Foundation

One task at a time. A task is ticked only after its check passes. When the step is done, replace this file with the next step's tasks.

- [x] **Backend skeleton:** `uv` project in `backend/` with FastAPI and a health endpoint. The logger is already in `backend/core/`.
  - Check: `curl localhost:8000/health` returns 200.
- [ ] **Database connection:** synchronous SQLAlchemy to local Postgres.
  - Check: `SELECT version();` run through the app's SQLAlchemy engine returns a PostgreSQL 18 row.
<!-- Deferred (see DEFER.md): pgvector
  - `pgvector` enabled. Check: `SELECT extversion FROM pg_extension WHERE extname = 'vector';` returns a row.
-->
- [ ] **Tables:**
  - `vehicles` (height, weight, length, width, axle, hazmat status, mpg, tank size)
  - `routes` (origin, destination, geometry, constraints)
<!-- Deferred (see DEFER.md): RAG tables
  - `regulatory_docs`, `document_chunks`
-->
  - Check: a test inserts and reads back a row in each.
- [ ] **Frontend shell:** React + TypeScript in `frontend/` with a Leaflet map.
  - Check: the map renders on `localhost:5173`.

## Open Questions

- ~~Migration tool, or create the tables directly for now?~~ Resolved: Alembic (see [tech-stack.md](tech-stack.md)).
<!-- Deferred (see DEFER.md): embedding model
- Embedding model: it fixes the vector column size in `document_chunks`.
-->
