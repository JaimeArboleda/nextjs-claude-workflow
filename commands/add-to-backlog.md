---
name: add-to-backlog
description: Add new items to backlog
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - AskUserQuestion
---

# Add to Backlog

## Steps

1. **Check if `planning/backlog.md` exists**. Create `planning/` directory if needed.

2. **Gather item info** via AskUserQuestion:
   - **Description** (1-2 sentences)
   - **Type**: Feature, Bug, or Technical Debt
   - **Priority** (optional): High, Medium, Low
   - **Tags** (optional): comma-separated (e.g., "auth, security, mvp")
   - **Dependencies** (optional): IDs of items this depends on

3. **Generate sequential ID**: Find highest ID in backlog (e.g., #042), increment to #043. Start at #001 if no backlog.

4. **Add item to backlog**. If file doesn't exist, create with template:
   ```markdown
   # Backlog

   ## Features

   ## Bugs

   ## Technical Debt
   ```

   Item format:
   ```markdown
   - [ ] Description (#XXX) [tag1, tag2] {priority: High} {depends-on: #YYY}
   ```

   Add to the appropriate section (Features/Bugs/Technical Debt).

5. **Output**: Show added item, ID, and section.

## Notes

- IDs are sequential across ALL types (not per-type)
- Tags: lowercase, hyphen-separated (e.g., "user-auth")
- Dependencies optional: `{depends-on: #001}` or `{depends-on: #001, #003}`
- If user wants multiple items, repeat the process for each
