# Boxed Out

## Project Overview

An AI-powered geospatial pre-trip routing planner for commercial truck drivers. It bridges the gaps between consumer maps and strict constraints of commercial trucking.

## Reference Documents

- **Requirements:** Read ./plan/REQUIREMENTS.md before planning a new feature or project chunk evaluation.
- **Tech Stack:** Read ./plan/tech-stack.md for the frameworks and tools in use.
- **Architecture:** Read ./plan/ARCHITECTURE.md for the system diagram and project design.
- **Roadmap:** Read ./plan/ROADMAP.md for whole-project progress.
- **Current Work:** Read ./plan/CURRENT.md before implementing anything.
- **Decisions:** Read ./DECISIONS.md before changing an established choice; record new decisions there.
- **Learning Goals:** Read ./plan/LEARNING_GOALS.md; the user acts as PM and validates the work.

## Core Build and Test Commands

- **Install Dependencies:** Use `uv sync` / `uv pip install -r ...` for Python work, or `npm install` for the frontend when applicable.
- **Run the App:** Use the backend and frontend commands defined in the project README or service-specific docs.

## Working Process

- **YAGNI:** Build only what the current task in CURRENT.md needs.
- **Validation:** With each change, say how to verify it and name any convention used.
- **README:** Describe only what works today, and update it in the same change that alters setup, run or test steps.

## 🛠️ Code Style & Development Conventions

- **Type Safety:** Strict TypeScript rules apply. Avoid using `any` under any circumstances.
- **Error Handling:** Fail early, fail hard, and use explicit custom exception classes rather than generic errors.
- **Unsure:** If there is uncertainty or a missing requirement, always ask the user before proceeding.
- **Separation of Content:** Break large endpoint logic into focused helper functions or modules with clear responsibility boundaries.
- **Implementation of Decisions:** When a decision or change is made, let the user know of such alongside a description of why that decision or change was made. If possible, include alternatives and comparisons.