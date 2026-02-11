# Development Workflow

## Overview

This project follows an iteration-based development workflow. All work is organized into **iterations** — complete units of work that move features from backlog to implementation.

## Key Files

### Project Documentation
- **`docs/overview.md`** - Project description, architecture, tech decisions
- **`docs/scope-changes.md`** - History of scope changes (helps understand legacy code)
- See **`.claude/documentation-rules.md`** for documentation standards.

### Planning Files
- **`planning/plan-overview.md`** - Strategic roadmap and milestones
- **`planning/backlog.md`** - Pending features, bugs, improvements (items removed when implemented)
  - Item format: `- Description (#XXX) [tags] {priority: High} {depends-on: #YYY}`
- **`planning/implemented.md`** - Completed backlog items, grouped by iteration
- **`planning/active/new-iteration.md`** - Items selected for current iteration
- **`planning/active/plan-iteration.md`** - Detailed implementation plan
- **`planning/active/log-iteration.md`** - Real-time log of changes during implementation

### Iteration History
- **`planning/history/iteration-XXX/`** - Archived completed iterations
  - `items.md` - What was planned
  - `plan.md` - Implementation plan
  - `summary.md` - What was actually done (AI-generated summary)
  - `human-tests.md` - QA checklist
  - `pending.md` - (optional) Unfinished work
  - `fixes.md` - (optional) Hotfixes applied after testing
  - `tests-results.md` - (optional) Manual test results

### Consistency Rule
All files in `planning/active/` and `planning/history/` must include the iteration number in their `# ` heading (e.g., `# Iteration 003 Summary`). Verify with:
```bash
python ${CLAUDE_PLUGIN_ROOT}/scripts/consistency-check.py
```

## Workflow Stages

### 1. Project Initialization
- `/start-project` - Create `docs/overview.md` and project scaffold
- `/create-plan-overview` - Generate `planning/plan-overview.md`
- `/change-scope` - Modify project direction top-down (when needed)

### 2. Backlog Management
- `/add-to-backlog` - Add features, bugs, or tech debt to `planning/backlog.md`

### 3. Iteration Planning
- `/pick-from-backlog` - Select items for new iteration based on criteria
- `/add-feature` - Add specific feature directly to current iteration
- `/plan-iteration` - Create detailed `plan-iteration.md` with steps, files, risks

### 4. Implementation
- `/implement-iteration` - Execute the plan, maintain `log-iteration.md`
- `/checkpoint-iteration` - Create progress snapshot in the log

### 5. Testing and Finalization
- `/test-iteration` - Run automated tests from the plan's testing strategy
- `/finalize-iteration` - Archive iteration to `planning/history/iteration-XXX/`, move completed items to `implemented.md`, return incomplete items to backlog
- `/document-tests` - Format user test results into `tests-results.md`
- `/hotfix` - Fix issues found during manual testing, document in `fixes.md`

### 6. Quick & Flexible Modes
- `/quick-feature` - Implement small changes immediately, auto-create iteration record
- `/where-am-i` - Comprehensive project status summary
- `/recover` - Intelligent recovery from interrupted sessions
- `/help` - Interactive guidance about the workflow

### 7. Refinement & Maintenance
- `/refine-plan` - Update an existing implementation plan
- `/refine-implementation` - Fix or improve existing code
- `/sync-docs` - Adopt workflow for existing projects
- `/check-docs` - Documentation health check (read-only)

## Git Branch Strategy

- **Start iteration**: `git checkout -b iteration/XXX-brief-description`
- **Quick features**: `git checkout -b quick/brief-description`
- **Hotfixes**: `git checkout -b hotfix/XXX-brief-description`
- **After finalization**: Merge branch to main, delete feature branch
- **Commit at milestones**: After plan, implement, and finalize

## Best Practices

### Planning
- Keep iterations small and focused (3-5 features max)
- Review dependencies before selecting backlog items
- Use `/change-scope` when project direction changes (not ad-hoc edits)

### Implementation
- Start fresh sessions for implementation (use `plan-iteration.md` as context)
- Update `log-iteration.md` as you go, not retrospectively
- Use `/checkpoint-iteration` before breaks or before risky changes
- Commit to git after significant milestones

### Backlog & Specs
- Use consistent IDs (#001, #002) across all types
- Mark dependencies: `{depends-on: #001}`
- Add tags for filtering: `[performance]`, `[ui]`, `[bug]`
- Periodically review and prune outdated items
- **Full spec view**: `backlog.md` (pending) + `implemented.md` (done) = complete project specs
- Completed items are automatically moved to `implemented.md` during `/finalize-iteration`

### Testing
- Run `/test-iteration` before finalizing
- Follow `human-tests.md` checklist after finalization
- Document results with `/document-tests`
- Apply fixes with `/hotfix` when issues are found

## Iteration Numbering

Sequential starting from 001. All files within an iteration must include the number in their title heading (e.g., `# Iteration 003 Summary`).

## Recovery and Rollback

If an iteration needs to be abandoned:
1. Document reasons in `log-iteration.md`
2. Run `/finalize-iteration` to archive the attempt
3. Incomplete items return to `backlog.md` via `pending.md`; completed items move to `implemented.md`
