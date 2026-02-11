---
name: change-scope
description: Introduce project scope changes top-down
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - AskUserQuestion
---

# Change Scope

Modify project direction top-down: overview first, then plan, then backlog.

## Steps

1. **Gather scope change info** via AskUserQuestion:
   - What is changing and why
   - What should be removed or deprioritized
   - What should be added or prioritized

2. **Read current state**: `docs/overview.md` (error if missing), `planning/plan-overview.md`, `planning/backlog.md`, `planning/implemented.md`, `docs/scope-changes.md` (all if they exist).

3. **Show dry-run preview**: Before any changes, present what will be modified in each file. Ask user to confirm.

4. **Update `docs/overview.md`**: Modify to reflect new scope. It should read as the current truth, not show history.

5. **Create or append to `docs/scope-changes.md`**:
   ```markdown
   ## Scope Change - [Date]

   ### What Changed
   [Description]

   ### Reason
   [Why]

   ### Impact on Existing Code
   - [Area]: [How existing code is affected]

   ### Features Removed/Deprioritized
   - [Feature]: [Reason]

   ### Features Added/Prioritized
   - [Feature]: [Description]

   ---
   ```

6. **Update `planning/plan-overview.md`** (if exists): Revise phases, mark deprecated milestones, add new phases.

7. **Update `planning/backlog.md`** (if exists): Mark irrelevant items with `[Deprioritized: scope change DATE]` or remove them (ask user). Add new items, adjust priorities. Review `planning/implemented.md` to understand what's already built before deprioritizing related items.

8. **Output**: Summary of all changes. Recommend:
   ```
   git add docs/ planning/ && git commit -m "Scope change: [brief description]"
   ```

## Notes

- Always start with overview.md, then cascade down. Never modify backlog without updating overview first.
- The scope-changes.md file is critical for understanding why legacy code might not match the current overview.
