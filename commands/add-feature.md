---
name: add-feature
description: Add specific feature directly to current iteration
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Grep
  - AskUserQuestion
---

# Add Feature

## Steps

1. **Gather feature description** via AskUserQuestion (1-2 sentences).

2. **Search backlog for duplicates**: Read `planning/backlog.md` (if exists) and search for similar items. If a match is found, ask: "Found similar item: [description] (#XXX). Same one?" If yes, copy it to iteration (it stays in backlog until finalized).

3. **Handle ID**:
   - If from backlog: preserve existing ID and metadata
   - If new: generate next sequential ID from backlog (or #001 if no backlog)

4. **Create or update `planning/active/new-iteration.md`**:
   - If file doesn't exist, run guard and get iteration number:
     ```bash
     python "${CLAUDE_PLUGIN_ROOT}/scripts/check-active-iteration.py"
     python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
     ```
   - Create or append to the "Added Manually" section:
     ```markdown
     # Iteration XXX Items

     ## Selected from Backlog
     (Items picked via /pick-from-backlog appear here)

     ## Added Manually
     - Description (#NNN) [tags]
     ```

5. **Output**: Show added item, whether from backlog or new. Next: `/plan-iteration`
