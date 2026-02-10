---
name: pick-from-backlog
description: Select items from backlog for a new iteration
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - AskUserQuestion
---

# Pick from Backlog

## Steps

1. **Guard: check for active iteration**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/check-active-iteration.py"
   ```
   If active iteration exists, warn user and ask to confirm overwrite or finalize first.

2. **Read `planning/backlog.md`** (error if missing: "Run `/add-to-backlog` first."). Parse all items.

3. **Get selection criteria** via AskUserQuestion: "What would you like to work on?" User might say "authentication features", "high priority bugs", "items tagged mvp", or ask you to suggest.

4. **Filter and present matching items**. If user asked for suggestions, recommend based on priority, dependencies (no blockers), and logical grouping. Confirm selection.

5. **Get next iteration number**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
   ```

6. **Create `planning/active/new-iteration.md`** (create `planning/active/` if needed):
   ```markdown
   # Iteration XXX Items

   ## Selected from Backlog
   - [ ] Description (#NNN) [tags] {priority: X}

   ## Added Manually
   (Items added via /add-feature will appear here)
   ```

7. **Mark items as picked in backlog**: Change `- [ ]` to `- [x]` for selected items. Do NOT remove them.

8. **Suggest git branch**:
   ```
   Recommended: git checkout -b iteration/XXX-brief-description
   ```

9. **Run consistency check**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/consistency-check.py"
   ```

10. **Output**: List items added, their IDs. Next: `/plan-iteration`
