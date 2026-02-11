---
name: where-am-i
description: Generate project status summary for quick context
allowed-tools:
  - Read
  - Glob
  - Bash
---

# Where Am I

Generate a comprehensive project status summary for instant context.

## Steps

1. **Gather information**:
   - Read `docs/overview.md`, `README.md`, `package.json` (whatever exists)
   - Check `planning/active/` files (new-iteration.md, plan-iteration.md, log-iteration.md)
   - Get iteration history:
     ```bash
     python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
     ```
   - Read the most recent 1-2 iteration summaries
   - Read `planning/plan-overview.md`, `planning/backlog.md`, and `planning/implemented.md` (if exist)

2. **Analyze current state**: Is there an active iteration? What step? Any blockers? Are we between iterations?

3. **Output a scannable summary**:
   ```markdown
   # Project Status Summary
   **Generated:** [Date]

   ## Project Overview
   **Name:** [name] | **Tech:** [key technologies]

   ## Current Focus
   **Status:** Active Iteration XXX | Between Iterations | Ready to Start
   **Progress:** Step X of Y (Z%)
   **Blockers:** None / [description]

   ## Recent Progress
   **Last iteration:** XXX ([date]) - [what was done]

   ## What's Next
   **Recommended action:** [specific command and why]

   ## Specs Overview
   **Pending (backlog):** X items (Y high priority)
   **Implemented:** Z items (across N iterations)
   **Suggested focus:** [based on priorities]

   ## Quick Stats
   - Iterations completed: X
   - Active iteration: Yes/No
   - Pending backlog items: X
   - Implemented items: Z
   ```

## Notes

- Make recommendations specific: "Run `/implement-iteration` to continue Step 4" not "continue working".
- If there's nothing in progress, suggest what to do next based on backlog priorities.
