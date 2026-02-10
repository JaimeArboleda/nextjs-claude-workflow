---
name: test-iteration
description: Run tests for current iteration based on testing strategy
allowed-tools:
  - Read
  - Edit
  - Bash
  - AskUserQuestion
---

# Test Iteration

Run before `/finalize-iteration` to ensure quality.

## Steps

1. **Read `planning/active/plan-iteration.md`** (error if missing). Find the "Testing Strategy" section. Also read `planning/active/log-iteration.md` to understand what was implemented.

2. **Ask user about test scope** via AskUserQuestion:
   - "All automated tests (unit + integration + e2e + lint)"
   - "Only unit tests"
   - "Only tests related to changed code"
   - "Custom test command"

3. **Execute tests** in order (fast to slow): type-check, lint, unit, integration, e2e. Stop early if critical failures.

4. **Append results to `planning/active/log-iteration.md`**:
   ```markdown
   ---
   ## TESTING - [Date Time]

   ### Results
   - **Type check:** ✅ Passed | ❌ Failed
   - **Lint:** ✅ Passed | ⚠️ Warnings | ❌ Errors
   - **Unit tests:** X/Y passed
   - **Integration tests:** X/Y passed
   - **Coverage:** X%

   ### Issues Found
   - Issue 1: [description]

   ### Overall: ✅ Passing | ❌ Failing
   ---
   ```

5. **Analyze and recommend**:
   - All pass: "Ready to finalize. Run `/finalize-iteration`"
   - Failures: Ask user to fix now (`/refine-implementation`) or proceed anyway (warn)
   - Warnings: Note them, ask if they should be addressed

## Notes

- Run fast tests first (lint, type-check) before slow ones (e2e).
- If tests fail massively, don't waste time on slower test suites.
