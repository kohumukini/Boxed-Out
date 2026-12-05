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