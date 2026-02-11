---
name: sync-docs
description: Synchronize documentation for projects adopting this workflow
allowed-tools:
  - Read
  - Write
  - Bash
  - Glob
  - Grep
  - AskUserQuestion
---

# Sync Docs

Help existing projects adopt the workflow by creating documentation from existing code.

## Steps

1. **Scan project**: Use Glob to find `package.json`, `README.md`, code structure (`app/`, `components/`, `lib/`), and any existing documentation.

2. **Check which workflow files exist**: `docs/overview.md`, `planning/plan-overview.md`, `planning/backlog.md`, `planning/implemented.md`, `.claude/workflow.md`, `.claude/documentation-rules.md`. For any that exist, ask: "Overwrite, merge, or skip?"

3. **Copy workflow templates** (if needed):
   ```bash
   mkdir -p .claude docs/routes docs/apis planning/active planning/history
   cp "${CLAUDE_PLUGIN_ROOT}/templates/workflow.md" .claude/workflow.md
   cp "${CLAUDE_PLUGIN_ROOT}/templates/documentation-rules.md" .claude/documentation-rules.md
   ```

4. **Create `docs/overview.md`** by analyzing README, package.json, code structure, and route/API definitions. Ask user to fill gaps (objectives, target users, success criteria). Follow Layer 1 format.

5. **Create `planning/plan-overview.md`** by analyzing current project state, TODO comments in code, and incomplete features.

6. **Initialize `planning/backlog.md`**: Use Grep to find TODO/FIXME comments. Present found items to user, let them confirm or modify before adding.

7. **Create baseline iteration archive** at `planning/history/iteration-001/`:
   ```markdown
   # Iteration 001 Summary

   **Type:** Pre-Workflow Baseline
   **Completed:** [Date]

   ## What Exists
   This iteration documents the project state before adopting the workflow.

   **Implemented features:**
   - [Feature 1]
   - [Feature 2]

   ## Current Tech Stack
   [From package.json]

   ## Project Structure
   [Current directory layout]
   ```

8. **Output**: List all files/dirs created. Recommend:
   ```
   git add docs/ planning/ .claude/ && git commit -m "Adopt iteration workflow"
   ```
   Next: "Review `docs/overview.md`, then `/pick-from-backlog`"

## Notes

- Infer intelligently from code, README, and package.json. Ask for what can't be inferred.
- Document what actually exists, not the ideal state.
- If git analysis is useful, run `git log --oneline -20` for recent context.
