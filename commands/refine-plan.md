---
name: refine-plan
description: Improve or update an existing implementation plan
allowed-tools:
  - Read
  - Edit
  - Write
  - AskUserQuestion
---

# Refine Plan

## Steps

1. **Read `planning/active/plan-iteration.md`** (error if missing: "Run `/plan-iteration` first.").

2. **Ask what needs to change** via AskUserQuestion. Common refinements: add missing steps, break down complex steps, reorder for dependencies, add detail, revise approach.

3. **Make the refinements**: Update step numbering, fix dependency references, maintain consistent format.

4. **Document the refinement** by adding a "Refinements" section at the top of the plan:
   ```markdown
   ## Refinements

   **[Date]:** [Brief description of what changed and why]
   ```

5. **Output**: Explain changes, show new step count if changed. Next: `/implement-iteration`

## Notes

- If >50% of the plan changes, consider regenerating with `/plan-iteration` instead.
- Check `log-iteration.md` to avoid changing already-completed steps.
