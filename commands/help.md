---
name: help
description: Interactive help and guidance for the workflow
allowed-tools:
  - Read
  - Glob
  - Bash
  - AskUserQuestion
---

# Help

## Steps

1. **Ask what help is needed** via AskUserQuestion:
   - "How does this workflow work?" (general overview)
   - "What command should I use now?" (state-based recommendation)
   - "Explain a specific command" (detailed explanation)
   - "I'm stuck" (troubleshooting)

2. **Based on choice**:

   **General overview**: Explain iteration lifecycle (backlog -> plan -> implement -> test -> finalize), three documentation layers, flexible modes (quick-feature, recovery).

   **State-based recommendation**: Check which files exist and recommend:
   - No overview: `/start-project`
   - No plan-overview: `/create-plan-overview`
   - Empty backlog: `/add-to-backlog`
   - Has backlog, no active iteration: `/pick-from-backlog`
   - Has items, no plan: `/plan-iteration`
   - Has plan, no log: `/implement-iteration`
   - Has log (in progress): continue `/implement-iteration` or `/checkpoint-iteration`
   - Implementation complete: `/test-iteration` then `/finalize-iteration`
   - Between iterations: `/pick-from-backlog` or `/quick-feature`

   **Explain command**: Describe purpose, prerequisites, what it produces, and what comes next for any of the 21 commands.

   **Troubleshooting**: Analyze state, look for inconsistencies, suggest fixes.

3. **Offer to continue**: Ask if they need more help.

## Notes

- This command is read-only guidance, it doesn't modify files.
- Available commands: start-project, create-plan-overview, add-to-backlog, pick-from-backlog, add-feature, plan-iteration, implement-iteration, checkpoint-iteration, test-iteration, finalize-iteration, quick-feature, where-am-i, recover, refine-plan, refine-implementation, sync-docs, check-docs, change-scope, hotfix, document-tests, help
