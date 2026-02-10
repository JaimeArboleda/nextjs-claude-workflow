---
name: quick-feature
description: Implement a small feature immediately without full iteration ceremony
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

# Quick Feature

For small, focused changes that don't warrant a full iteration: bug fixes, minor features, small refactorings.

## Steps

1. **Gather info** via AskUserQuestion:
   - What feature/change to implement (be specific)
   - Why it's needed

2. **Read context**: Read `docs/overview.md` (if exists), explore project structure with Glob.

3. **Use EnterPlanMode** to plan and implement the change properly.

4. **After implementation, create lightweight iteration record**:

   a. Get next iteration number:
      ```bash
      python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
      ```

   b. Create `planning/history/iteration-XXX/summary.md`:
      ```markdown
      # Iteration XXX Summary

      **Type:** Quick Feature
      **Completed:** [Date]

      ## Feature Implemented
      [Description]

      ## Reason
      [Why needed]

      ## Changes Made
      - `file1.ts`: [description]
      - `file2.ts`: [description]

      ## Testing
      - [ ] [What to test manually]
      ```

   c. If `planning/backlog.md` exists, add: "Document quick feature: [name] (#XXX) [docs, quick-feature]"

   d. Run consistency check:
      ```bash
      python "${CLAUDE_PLUGIN_ROOT}/scripts/consistency-check.py"
      ```

5. **Output**: Confirm implementation, show iteration number and files changed. Recommend:
   ```
   git checkout -b quick/brief-description  # if not already on a branch
   git add -A && git commit -m "Quick feature: [description]"
   ```

## Notes

- Use for changes affecting <5 files. For larger changes, use the full iteration workflow.
- Every change gets an iteration record for traceability.
