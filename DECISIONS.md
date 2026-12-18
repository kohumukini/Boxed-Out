# Architecture Decision Records

Decisions made when building Boxed Out, newest first. Each record contains what was chosen, what was rejected, and the cost.

>[!NOTE]
> UNIQUE entries may lack #/5 fields (context, decision, rejected, cost, status) or may have alternative fields

<!-- Template -->

<!-- 
## YYYY-MM-DD — Decision title

* **Status:** Does the change still exist? Or has it been overwritten?
* **Context:** Context describing the piece
* **Decision:** Decision implemented
* **Rejected:** Alternatives Rejected
* **Trade-offs / Cost:** What did choosing this decision cost

* [Optional] **Result:** What was the result? 

-->

## 2026-12-18 — Defer AI and RAG Beyond the MVP

* **Status:** Active
* **Context:** The core product is truck specs, a route and restriction checks on a map. AI and retrieval add cost, external dependencies and complexity before that core works.
* **Decision:** Defer natural language input, the LLM briefing, regulatory RAG, `pgvector`, retrieval quality work and analytics. The text stays in the plan documents as HTML comments, and [DEFER.md](DEFER.md) lists each item.
* **Rejected:** Building RAG as Step 2; deleting the deferred text outright
* **Trade-offs / Cost:**
    * Results cover recorded restrictions only, with no regulation text
    * Restoring a feature means re-planning it against the code as it exists then

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-18 — Alembic for Migrations

* **Status:** Active
* **Context:** CURRENT.md asked whether to use a migration tool or create the tables directly.
* **Decision:** Use Alembic for schema migrations.
* **Rejected:** `Base.metadata.create_all()` with no migration history
* **Trade-offs / Cost:** An extra tool and a migration step to learn now, in exchange for no schema rework when tables change later

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-13 — Iterative Planning (YAGNI)

* **Status:** Active
* **Context:** Planning the whole project in detail up front is unreliable.
* **Decision:** Plan iteratively with a project roadmap (`ROADMAP.md`) and a current-step file (`CURRENT.md`).
* **Rejected:** A single detailed up-front plan
* **Trade-offs / Cost:** Later design choices stay open and may cause rework

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-13 — Sibling `backend/` and `frontend/`

* **Status:** Active
* **Context:** The project has two applications in different languages.
* **Decision:** Keep `backend/` and `frontend/` as sibling directories.
* **Rejected:** A shared `src/` directory
* **Trade-offs / Cost:** Separate dependency and tooling setup for each

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-13 — Single User

* **Status:** Active
* **Context:** The MVP serves one driver.
* **Decision:** Build for a single user only.
* **Rejected:** Multi-user, fleet-level management
* **Trade-offs / Cost:** Adding users later would need schema and auth changes

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-13 — Local PostgreSQL

* **Status:** Active
* **Context:** Development is local first, with deployment afterwards.
* **Decision:** Run PostgreSQL with `pgvector` in the Dev Container.
* **Rejected:** Supabase (cloud-hosted)
* **Trade-offs / Cost:** A database host must be chosen and set up at deployment time

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-12 — Isolate Dev Environment to Dev Container

* **Status:** Active 
* **Context:** First project built primarily with agentic coding tools (Claude Code) over hand-rolled code. Agents run bash commands that can directly impact the host.
* **Decision:** Standardize development within a dedicated Docker Dev Container
* **Rejected:** Using Agentic Coding within host environment
* **Trade-offs / Cost:** 
    * Initial setup & maintenance of `.devcontainer` config files
    * Added overhead for image builds and container rebuilds on dependency change  


## 2026-12-04 — Learning Scope Drives Product Scope

* **Status:** Active
* **Context:** Scope creep is a major issue to avoid. Learning scope is defined by what work is being done, and what is being learned. Product scope is the scope of the medium, the project that is being built as a result of the Learning Scope

* **Decision:** Limit Product Scope by setting the Learning Scope as the primary driver

* **Rejected:** Limitless Scopes, Limiting Learning Scope, Hard Ceiling for Product Scope

* **Trade-offs / Cost:** Project features & implementations during MVP creation

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-04 — Use Synchronous SQLAlchemy

* **Status:** Active
* **Context:** The MVP is scoped to a single user. Introducing async patterns adds cognitive overhead and development complexity that is disproportionate to the current learning and product goals.
* **Decision:** Build the data layer using synchronous SQLAlchemy and omit async support.
* **Rejected:** Asynchronous SQLAlchemy (`asyncio` / `asyncpg`).
* **Trade-offs / Cost:** Lowered scalable ceiling and potential refactoring effort if the product scales to multiple concurrent users later.

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-04 — FastAPI Backend

* **Status:** Active
* **Context:** Backend system & routing can be built using different frameworks. FastAPI is the most familiar and most frequently used framework.
* **Decision:** FastAPI for Backend
* **Rejected:** Django, Flask
* **Trade-offs / Cost:** Lowered scalable ceiling and increased workload to build custom routing & backend logic

<!--
    DECISION 
    RECORD
    SPLITTER
-->

## 2026-12-04 — Data Coverage, !Legal Compliance

* **Status:** Active
* **Context:** Information regarding regulations requires API outsourcing. Outsourced specifications either do not contain specific metrics, or were not recently updated (reported as updated every 24 months)
* **Decision:** Project focus lies in removing route options, with scope lying in avoiding routes based on recorded data
* **Rejected:** Legal statement & claiming legal compliance
* **Trade-offs / Cost:** 
  * Reduced Verifiability: The system cannot prove a route is legally permissible, only that it avoids known recorded hazards/restrictions.
  * Up to a 24-month lag means restrictions may be missed, and changes may go unaccounted for
  * Verification shifts back to user

<!--
    DECISION 
    RECORD
    SPLITTER
-->