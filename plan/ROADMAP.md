# Project Roadmap

Whole-project progress. The step being built now is detailed in [CURRENT.md](CURRENT.md).

- [ ] **1. Foundation:** FastAPI backend, local Postgres, tables, React map shell.
  - Done when: the API answers a health check, the tables exist and the map renders.
<!-- Deferred (see DEFER.md): Regulatory RAG
- [ ] **2. Regulatory RAG:** parse DOT documents, embed, store, search, brief.
  - Done when: a question returns a briefing that cites the retrieved text.
-->
- [ ] **3. Route and restriction checks:** get route geometry and flag clearance, weight, hazmat and roadway restrictions.
  - Done when: a route with a known low bridge is flagged.
- [ ] **4. Map experience:** truck and haul inputs, route overlay, alerts.
  - Done when: a trip can be planned end to end in the browser.
- [ ] **5. Deployment:** choose a host and deploy.
  - Done when: the flow from step 4 works on the deployed app.

Deferred features and ideas are in [DEFER.md](../DEFER.md).
