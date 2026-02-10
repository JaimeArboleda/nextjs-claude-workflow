# Next.js Claude Workflow Plugin

Iteration-based development workflow plugin for Claude Code. Manages the full cycle from backlog to implementation with 21 commands.

## Installation

Add to your project's `.claude/settings.json`:
```json
{
  "plugins": ["/path/to/nextjs-claude-workflow"]
}
```

## Available Commands (21)

### Quick Start & Context
- `/start-project` - Initialize project with overview document and scaffold
- `/where-am-i` - Get comprehensive project status summary
- `/recover` - Auto-recover from interrupted sessions
- `/help` - Interactive help and guidance

### Planning & Strategy
- `/create-plan-overview` - Generate strategic development roadmap
- `/add-to-backlog` - Add new items to backlog
- `/pick-from-backlog` - Select items for a new iteration
- `/add-feature` - Add specific feature to current iteration
- `/change-scope` - Introduce project scope changes top-down

### Implementation
- `/plan-iteration` - Create detailed implementation plan
- `/implement-iteration` - Execute the plan autonomously
- `/checkpoint-iteration` - Create work-in-progress snapshot
- `/quick-feature` - Implement small features immediately

### Quality & Testing
- `/test-iteration` - Run tests from testing strategy
- `/finalize-iteration` - Archive completed iteration
- `/hotfix` - Apply fixes after manual testing
- `/document-tests` - Document manual test results
- `/refine-plan` - Improve existing implementation plan
- `/refine-implementation` - Fix or improve implementation

### Documentation
- `/sync-docs` - Adopt workflow for existing projects
- `/check-docs` - Check documentation health and staleness

## Workflow Overview

### Structured Iteration (Full Workflow)
1. **Initialize**: `/start-project` -> `/create-plan-overview`
2. **Plan**: `/add-to-backlog` or `/pick-from-backlog` -> `/plan-iteration`
3. **Execute**: `/implement-iteration` (with optional `/checkpoint-iteration`)
4. **Test**: `/test-iteration`
5. **Finalize**: `/finalize-iteration` -> manual testing -> `/document-tests`
6. **Fix**: `/hotfix` if issues found

### Quick Mode
- `/quick-feature` -> implement immediately, auto-archive
- `/where-am-i` -> instant context, `/recover` -> resume work

## File Structure

The plugin creates and manages these files in your project:

```
your-project/
├── docs/
│   ├── overview.md              # Project overview (Layer 1)
│   └── scope-changes.md         # Scope change history
├── planning/
│   ├── plan-overview.md         # Strategic roadmap
│   ├── backlog.md               # All pending work
│   ├── active/
│   │   ├── new-iteration.md     # Current iteration items
│   │   ├── plan-iteration.md    # Detailed plan
│   │   └── log-iteration.md     # Implementation log
│   └── history/
│       └── iteration-XXX/       # Archived iterations
│           ├── items.md
│           ├── plan.md
│           ├── summary.md
│           ├── human-tests.md   # QA checklist
│           ├── pending.md       # (optional)
│           ├── fixes.md         # (optional)
│           └── tests-results.md # (optional)
└── .claude/
    ├── CLAUDE.md                # Project rules and conventions
    ├── workflow.md              # Workflow documentation
    └── documentation-rules.md   # Documentation standards
```

## Templates

The plugin includes templates in `templates/`:
- `workflow.md` - Workflow process documentation
- `documentation-rules.md` - Documentation standards
- `CLAUDE.md` - Next.js best practices and project rules

Copied to your project via `/start-project` or `/sync-docs`. Customize the templates in the plugin directory to apply changes to all new projects.

## Git Branch Strategy

The workflow recommends:
- `iteration/XXX-description` branches for iterations
- `quick/description` branches for quick features
- `hotfix/XXX-description` branches for hotfixes
- Merge to main after finalization

## Requirements

- Claude Code CLI
- Python 3 (for utility scripts)
- Git (recommended)

## Usage Examples

```bash
# New project
/start-project
/create-plan-overview
/add-to-backlog

# Iteration cycle
/pick-from-backlog          # Select work
/plan-iteration             # Plan it
/implement-iteration        # Build it
/test-iteration             # Test it
/finalize-iteration         # Archive it

# Quick changes
/quick-feature              # Small feature with auto-archive

# Session management
/where-am-i                 # Get oriented
/recover                    # Resume after interruption
/help                       # Learn the workflow
```

## License

MIT
