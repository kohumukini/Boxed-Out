# Project Roadmap

Whole-project progress. The step being built now is detailed in [CURRENT.md](CURRENT.md).

- [ ] **1. Foundation:** FastAPI backend, local Postgres with `pgvector`, tables, React map shell.
  - Done when: the API answers a health check, the tables exist and the map renders.
- [ ] **2. Regulatory RAG:** parse DOT documents, embed, store, search, brief.
  - Done when: a question returns a briefing that cites the retrieved text.
- [ ] **3. Route and restriction checks:** get route geometry and flag clearance, weight, hazmat and roadway restrictions.
  - Done when: a route with a known low bridge is flagged.
- [ ] **4. Map experience:** truck and haul inputs, route overlay, alerts.
  - Done when: a trip can be planned end to end in the browser.
- [ ] **5. Deployment:** choose a host and deploy.
  - Done when: the flow from step 4 works on the deployed app.

## Later

Ideas, not commitments. One moves into the steps above only when a real need shows up.

- LLM gate to skip unnecessary Groq calls, storing the reason for each decision
- Response caching
- Reranking of retrieved chunks
- Hybrid (semantic + lexical) search
- Retrieval quality, latency and token tracking
- Route and alert charts (Recharts)
