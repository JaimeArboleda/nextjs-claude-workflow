# Documentation Guide for Next.js Applications

## Principles

1. Documentation must reflect the **actual system**, not the ideal system.
2. It must **scale** with the project, not become a burden.
3. It must help **change** the code, not just understand it.
4. **Code is the source of truth**, documentation is the map.

## Organization

Three layers:

* **Layer 1** – Orientation (`/docs/overview.md`): what the system **is**
* **Layer 2** – Structural (`/docs/routes/`, `/docs/apis/`, etc.): how things **work**
* **Layer 3** – Planning (`/planning/`): how the system **evolves**

---

## Layer 1 – Orientation Document

Located at `/docs/overview.md`. Should be **brief** (5-7 pages max), **stable**, and **readable**.

### Contents

1. **Project Objective**: business problem, target audience, use cases, explicit non-scope
2. **General Architecture**: how Next.js is used in *this* project (App Router/Pages, SSR/SSG/ISR, data fetching)
3. **Key Technical Decisions**: only non-obvious ones (auth, state management, styling, validation, error handling)
4. **Project Map**: folder structure with responsibility descriptions

### Scope Changes (`/docs/scope-changes.md`)

Records significant scope changes: what changed, when, why, and impact on existing code.

---

## Layer 2 – Structural Documentation

Closely aligned with code, evolves with it.

### Route Documentation (`/docs/routes/<route>.md`)

For each relevant route: route path, main functionality, user role, important flows, relevant states, components, server actions, data fetching, edge cases.

> Document **behavior and flow**, not JSX or obvious props.

### API Documentation (`/docs/apis/<api>.md`)

For each endpoint: HTTP method, route, description, input, output, validations, side effects, external dependencies. Structure compatible with OpenAPI when possible.

### Database (`/docs/database.md`)

Logical model: entities, relationships, constraints, indexes, non-obvious decisions (denormalizations, performance duplications).

### Services (`/docs/services.md`)

For each non-interactive component: what it does, when it runs, dependencies, failure behavior. Special attention to cron jobs, webhooks, migrations.

### Per-Folder README

Add `README.md` in folders with relevant complexity (`/lib`, `/services`, `/scripts`). Only if needed.

---

## Layer 3 – Planning Documentation

Located at `/planning/`. See `.claude/workflow.md` for full details.

### Key Files

- **`planning/plan-overview.md`** - Strategic roadmap (phases, not tasks)
- **`planning/backlog.md`** - Pending work with IDs, types, priorities, tags, dependencies
- **`planning/active/`** - Current iteration (items, plan, log)
- **`planning/history/iteration-XXX/`** - Archived iterations (items, plan, summary, human-tests, pending, fixes, tests-results)

**All planning files must include the iteration number in their `# ` heading** (e.g., `# Iteration 003 Summary`).

---

## Anti-Patterns

* Aspirational documentation (documenting what you wish existed)
* Duplicating code in text
* Unmaintained diagrams
* Giant unstructured documents
* Explaining the framework instead of the project
