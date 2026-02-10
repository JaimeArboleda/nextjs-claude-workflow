---
name: hotfix
description: Apply fixes after manual testing of a finished iteration
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - EnterPlanMode
  - AskUserQuestion
---

# Hotfix

Apply fixes to issues found during manual testing of a completed iteration.

## Steps

1. **Get last iteration number**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
   ```
   Subtract 1 to get the last completed iteration. Error if no iterations exist.

2. **Read context**: Read `planning/history/iteration-XXX/summary.md` and `human-tests.md` (if exists). Also read `fixes.md` if it already exists (to append).

3. **Ask about the issues** via AskUserQuestion:
   - What needs fixing?
   - Severity: Critical (breaks functionality), Important (affects UX), Minor (cosmetic)

4. **Implement fixes** using EnterPlanMode for proper approach. Keep fixes minimal.

5. **Create or append to `planning/history/iteration-XXX/fixes.md`**:
   ```markdown
   # Iteration XXX Fixes

   ## Fix 1: [Brief Description]
   **Date:** [Date]
   **Severity:** Critical | Important | Minor
   **Issue:** [What was found]
   **Root Cause:** [Why it happened]
   **Fix:** [What was changed]
   **Files changed:**
   - `path/to/file.ts`: [description]
   **Verified:** [How verified]

   ---
   ```

6. **Output**: Confirm fixes applied. Recommend:
   ```
   git add -A && git commit -m "Hotfix for iteration XXX: [brief description]"
   ```

## Notes

- Keep fixes minimal. If a "fix" requires significant changes, suggest a new iteration instead.
- If the "fix" reveals that the approach is wrong, suggest `/refine-implementation` instead.
