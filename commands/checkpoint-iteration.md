---
name: checkpoint-iteration
description: Create a snapshot of work in progress
allowed-tools:
  - Read
  - Edit
  - AskUserQuestion
---

# Checkpoint Iteration

## Steps

1. **Read `planning/active/log-iteration.md`** (error if missing: "Run `/implement-iteration` first.").

2. **Gather checkpoint info** via AskUserQuestion:
   - Current status (e.g., "60% complete", "debugging issue")
   - Blockers (if any)
   - Next steps
   - Additional notes (optional)

3. **Append checkpoint to log**:
   ```markdown
   ---
   ## CHECKPOINT - [Date Time]
   **Current step:** [Step name/number]
   **Status:** [Percentage or description]
   **Blockers:** [Description or "None"]
   **Next steps:**
   - Next action 1
   - Next action 2
   **Notes:** [Additional context]
   ---
   ```

4. **Output**: Confirm checkpoint saved. "You can resume work with `/implement-iteration`"

## Notes

- Use when: taking a break, hitting a blocker, completing a major sub-section, or before risky changes.
- Use Edit tool to append (don't rewrite entire file).
