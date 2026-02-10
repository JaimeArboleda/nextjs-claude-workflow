---
name: implement-iteration
description: Execute the implementation plan autonomously
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - TodoWrite
  - AskUserQuestion
---

# Implement Iteration

## Steps

1. **Read `planning/active/plan-iteration.md`** (error if missing: "Run `/plan-iteration` first."). Parse steps, dependencies, and file changes.

2. **Check for existing log**: If `planning/active/log-iteration.md` exists, ask: "Resume from where it left off, or start fresh?" If resuming, find the last completed step and continue from the next one.

3. **Present plan summary and get confirmation**:
   Show: number of steps, files affected, high-complexity steps, known risks. Ask to proceed.

4. **Use TodoWrite** to create a task list from the plan steps for progress tracking.

5. **Execute each step sequentially**:

   a. **Before each step**: Add log entry with status "In progress"
   b. **Implement the step**: Read files, make changes, follow the plan. Adapt if you discover a better approach, but note deviations in the log.
   c. **After each step**: Update log to "Completed", document changes, decisions, files modified. Update TodoWrite.
   d. **If blocked**: Log as "Blocked", document the issue, ask user how to proceed. Don't continue to dependent steps.

6. **Maintain `planning/active/log-iteration.md`** continuously (extract iteration number from plan title):
   ```markdown
   # Iteration XXX Implementation Log

   **Started:** [Date Time]
   **Status:** In Progress | Completed | Blocked

   ## Step 1: [Task Name] ✓
   **Related to:** #XXX
   **Changes made:**
   - Created `src/auth/login.ts`
   - Modified `app/api/route.ts`
   **Decisions:** [Key decisions made]

   ---

   ## Step 2: [Task Name] ⏸
   **Status:** Blocked
   **Blocker:** [Description]
   ```

7. **On completion**: Update log status to "Completed", run consistency check:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/consistency-check.py"
   ```
   Recommend:
   ```
   git add -A && git commit -m "Implement iteration XXX"
   ```
   Next: `/test-iteration` then `/finalize-iteration`

## Notes

- Log as you go, not retrospectively.
- Complete atomic units of work - don't leave half-implemented features.
- Test as you go - verify changes work before moving to next step.
