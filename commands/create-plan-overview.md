---
name: create-plan-overview
description: Generate strategic development roadmap based on overview
allowed-tools:
  - Read
  - Write
  - Bash
  - Glob
  - AskUserQuestion
---

# Create Plan Overview

## Steps

1. **Read `docs/overview.md`** (error if missing: "Run `/start-project` first.").

2. **Check for existing plan**: If `planning/plan-overview.md` exists, ask: "Regenerate, update, or cancel?"

3. **Generate strategic roadmap** by analyzing the overview. Identify phases, milestones, dependencies, and logical ordering.

4. **Create `planning/plan-overview.md`**:
   ```markdown
   # Strategic Development Plan - [Project Name]

   ## Overall Objective
   [From overview.md]

   ## Development Phases

   ### Phase 1: [Name]
   **Goal:** [What this achieves]
   **Major Components:**
   - Component 1
   - Component 2
   **Dependencies:** None / Phase X

   ### Phase 2: [Name]
   ...

   ## Key Milestones
   - [ ] Milestone 1
   - [ ] Milestone 2

   ## Technical Constraints
   [Architectural or technical constraints]

   ## Assumptions
   [Explicit assumptions]

   ## Success Criteria
   [Refined from overview.md]
   ```

5. **Output summary**: Confirm creation, highlight phases and milestones. Next: `/add-to-backlog` or `/pick-from-backlog`

## Notes

- HIGH-LEVEL plan only (phases, not tasks). Think weeks/months.
- Create `planning/` directory if it doesn't exist.
- If overview.md is too vague, ask user for clarification.
