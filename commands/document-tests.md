---
name: document-tests
description: Document manual test results for an iteration
allowed-tools:
  - Read
  - Write
  - Bash
  - AskUserQuestion
---

# Document Tests

Reformat user-provided test results into structured `tests-results.md` in the iteration history.

## Steps

1. **Get target iteration**:
   ```bash
   python "${CLAUDE_PLUGIN_ROOT}/scripts/get-next-iteration.py"
   ```
   Subtract 1 for the last iteration. Ask user: "Document tests for iteration-XXX, or a different one?"

2. **Get test results file** via AskUserQuestion: "Path to your test results file?" Accept any format.

3. **Read and analyze**: Parse the user's file. Cross-reference with `planning/history/iteration-XXX/human-tests.md` if it exists.

4. **Create `planning/history/iteration-XXX/tests-results.md`**:
   ```markdown
   # Iteration XXX Test Results

   **Tested:** [Date]
   **Source:** [User's original file]

   ## Summary
   - **Total tests:** [Count]
   - **Passed:** [Count]
   - **Failed:** [Count]
   - **Overall:** PASS | FAIL | PARTIAL

   ## Detailed Results

   ### [Feature/Area]
   - [x] Test case 1: PASS
   - [ ] Test case 2: FAIL - [description]

   ## Issues Found
   | # | Description | Severity | Feature |
   |---|-------------|----------|---------|
   | 1 | [Issue] | Critical/Important/Minor | [Feature] |

   ## Notes
   [Observations, environment details]
   ```

5. **Suggest follow-up**: If failures: `/hotfix` or `/add-to-backlog`. If all pass: "Iteration verified."
