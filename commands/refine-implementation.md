---
name: refine-implementation
description: Improve or fix existing implementation
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - AskUserQuestion
---

# Refine Implementation

## Steps

1. **Read context**: Check `planning/active/log-iteration.md` and `plan-iteration.md` (if they exist) for iteration context. Use Glob/Grep to explore the codebase.

2. **Ask what needs refinement** via AskUserQuestion:
   - What to improve or fix (be specific)
   - Why: bug fix, code quality, performance, missing functionality, test feedback

3. **Analyze target code**: Read relevant files, understand current implementation, identify what needs to change and its impact.

4. **Make the refinements**: Fix the issue, follow existing code patterns, add tests if needed.

5. **Log the refinement** (if `planning/active/log-iteration.md` exists):
   ```markdown
   ---
   ## REFINEMENT - [Date Time]
   **Type:** Bug Fix | Enhancement | Refactoring | Optimization
   **Target:** [What was refined]
   **Reason:** [Why]
   **Changes:** [Files and descriptions]
   ---
   ```

6. **Output**: What was refined, files changed, suggested next steps (run tests, review, etc.).
