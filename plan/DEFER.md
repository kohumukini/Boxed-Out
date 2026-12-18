# Deferred Work

Features and ideas left out of the MVP. Each is commented out in the plan documents, not deleted, so it can be restored. One moves back into [ROADMAP.md](plan/ROADMAP.md) only when a real need shows up.

**Why:** the MVP is the core of the product: truck specs, a route, and restriction checks shown on a map. AI and retrieval add cost and complexity before that core works (see [DECISIONS.md](DECISIONS.md)).

## AI and Natural Language

- **Natural language haul input:** plain-English haul descriptions, e.g. "Hauling a 14ft tall trailer with propane from Seattle to Portland". *(REQUIREMENTS §3.2, ARCHITECTURE request flow step 1)*
- **LLM briefing:** a short written briefing of the route results, using the Groq API. *(tech-stack, ARCHITECTURE request flow steps 4 and 5)*
- **Intent and risk gate:** an LLM gate that skips unnecessary Groq calls and stores the reason for each decision. *(from ROADMAP Later)*
- **Response caching:** reuse earlier answers instead of calling the LLM again. *(from ROADMAP Later)*
- **AI cost constraint:** keep LLM and embedding usage within free or low-cost tiers. Restore it together with any AI feature. *(REQUIREMENTS §4)*

## Regulatory RAG

- **Regulatory RAG step:** parse DOT documents, embed, store, search and brief. Was ROADMAP Step 2, whose done-when was "a question returns a briefing that cites the retrieved text". *(ROADMAP Step 2)*
- **Checks against retrieved regulations:** check the route against retrieved state DOT regulation text as well as the truck's limits. *(REQUIREMENTS §3.3, ARCHITECTURE request flow step 3)*
- **Regulation text on the map:** show the retrieved regulation text next to the alerts. *(REQUIREMENTS §3.5)*
- **Storing regulation texts:** an open question: whether to store the source texts so a result can point to the exact text used. *(REQUIREMENTS §2)*
- **Embeddings:** Hugging Face Inference API, and the choice of embedding model, which fixes the vector column size. *(tech-stack, CURRENT open questions)*
- **`pgvector`:** the Postgres vector extension. The `pgvector/pgvector:pg18` image still provides it, so enabling it later needs no container change. *(tech-stack, CURRENT database task, ARCHITECTURE diagram)*
- **RAG tables:** `regulatory_docs` and `document_chunks`. *(CURRENT tables task)*

## Retrieval Quality

These need RAG first.

- **Reranking** of retrieved chunks. *(from ROADMAP Later)*
- **Hybrid search** (semantic + lexical). *(from ROADMAP Later)*

## Analytics and Observability

- **Retrieval quality, latency and token tracking.** *(from ROADMAP Later)*
- **Route and alert charts** using Recharts. *(from ROADMAP Later)*

## Routing

Not deferred, but recorded here so the narrowing isn't lost.

- **Mapbox Directions:** dropped as a routing candidate until its truck profile support is verified. The verified candidates are OpenRouteService `driving-hgv` and self-hosted Valhalla `truck` costing. *(tech-stack)*
