---
name: check-docs
description: Check documentation health and staleness
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash
---

# Check Docs

Read-only analysis of documentation completeness and freshness.

## Steps

1. **Scan project structure**:
   - Routes: `app/**/page.tsx` and `app/**/page.js`
   - API endpoints: `app/api/**/route.ts` and `app/api/**/route.js`
   - Database: `prisma/schema.prisma` or equivalent
   - Services: `lib/`, `services/`

2. **Check Layer 1** (Overview):
   - Does `docs/overview.md` exist? Is it comprehensive?
   - Compare tech stack mentions with `package.json` versions.

3. **Check Layer 2** (Structural):
   - For each route: does `docs/routes/` have a matching doc?
   - For each API endpoint: does `docs/apis/` have a matching doc?
   - Does `docs/database.md` exist and cover all models?
   - Does `docs/services.md` exist and cover all services?
   - Find orphaned docs (docs for deleted code).

4. **Check Layer 3** (Planning):
   - Do `.claude/workflow.md` and `.claude/documentation-rules.md` exist?
   - Does `planning/plan-overview.md` exist?
   - Are completed iterations properly archived with summaries?

5. **Detect staleness** (if git available):
   ```bash
   git log --format="%H %ai" --since="3 months ago" -- docs/ 2>/dev/null | head -5
   ```
   Flag docs unchanged for 3+ months if code has changed.

6. **Output report**:
   ```markdown
   # Documentation Health Report
   **Generated:** [Date]

   ## Summary
   **Overall:** [Healthy | Needs Attention | Critical Gaps]
   - Layer 1: [status]
   - Layer 2: [status] - X of Y routes, X of Y APIs documented
   - Layer 3: [status]

   ## Critical Issues
   1. [Issue and recommended action]

   ## Warnings
   1. [Issue and recommended action]

   ## Recommendations
   - Immediate: [highest priority action]
   - Short-term: [this month]
   - Ongoing: Run `/check-docs` monthly
   ```

## Notes

- This is a read-only command. It reports issues but doesn't modify files.
- Recommend specific commands to fix issues (e.g., `/quick-feature "Document the X route"`).
