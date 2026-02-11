---
name: finalize-iteration
description: Archive completed iteration and prepare for next one
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - AskUserQuestion
---

# Finalize Iteration

## Steps

1. **Verify files exist**: Check `planning/active/new-iteration.md`, `plan-iteration.md`, and `log-iteration.md`. Error if any missing.

2. **Read and analyze the implementation log**: Identify completed steps (✓), blocked/failed steps (⏸, ✗), and what was actually implemented.

3. **Get next iteration number**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
   ```

4. **Validate with user**: "The next iteration number will be iteration-XXX. Correct?"

5. **Show dry-run plan before any changes**:
   - Files to create in `planning/history/iteration-XXX/`
   - Files to remove from `planning/active/`
   - Completed items to move to `planning/implemented.md`
   - Incomplete items to return to backlog
   - Ask user to confirm.

6. **Create archive directory**:
   ```bash
   mkdir -p planning/history/iteration-XXX
   ```

7. **Create archive files**:

   a. **items.md**: Copy from `new-iteration.md`, update title to `# Iteration XXX Items`
   b. **plan.md**: Copy from `plan-iteration.md`, update title to `# Iteration XXX Implementation Plan`
   c. **summary.md**: AI-generated summary (NOT a copy of the log):
      ```markdown
      # Iteration XXX Summary

      **Completed:** [Date]

      ## What Was Accomplished
      - [High-level accomplishments]

      ## Key Decisions
      - [Decision]: [rationale]

      ## Deviations from Plan
      - [What changed and why]

      ## Outcomes
      **What went well:** [items]
      **What could be improved:** [items]

      ## Incomplete Items
      - [If any, with reasons]
      ```
   d. **human-tests.md**: QA checklist based on what was implemented:
      ```markdown
      # Iteration XXX Manual Testing Checklist

      **Created:** [Date]

      ## Feature Tests
      ### [Feature Name]
      - [ ] Test case 1: [action and expected result]
      - [ ] Edge case: [scenario]

      ## Regression Tests
      - [ ] [Existing feature] still works

      ## Notes
      - [Setup needed or caveats]
      ```

8. **Handle backlog items**:

   a. **Classify items**: Cross-reference items from `new-iteration.md` against `log-iteration.md` to determine which were completed vs incomplete. Match by item ID (`#XXX`).

   b. **Move completed items to `implemented.md`**:
      - Read `planning/implemented.md` (or create it with `# Implemented` heading if it doesn't exist)
      - Append a `## Iteration XXX` section with completed items in their original format (no checkboxes)
      - **Remove** these items from `planning/backlog.md` by matching their ID
      - Items added via `/add-feature` that weren't originally in backlog are still recorded in `implemented.md`

   c. **Return incomplete items** (if any):
      - Create `planning/history/iteration-XXX/pending.md`
      - Add note `[Returned from iteration-XXX]` to these items in `planning/backlog.md`

9. **Clean up active directory**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/cleanup-active.py"
   ```

10. **Run consistency check**:
    ```bash
    python "${CLAUDE_PLUGIN_ROOT}/scripts/consistency-check.py"
    ```

11. **Output**: Confirm archive, list files, highlight incomplete items. Recommend:
    ```
    git add planning/history/iteration-XXX/ planning/implemented.md planning/backlog.md && git commit -m "Finalize iteration XXX"
    ```
    If using a branch: suggest merging to main.
    Next: "Review `planning/history/iteration-XXX/human-tests.md`, then `/pick-from-backlog`"
