---
name: recover
description: Auto-recover from interrupted implementation sessions
allowed-tools:
  - Read
  - Glob
  - Bash
  - AskUserQuestion
---

# Recover

Intelligent recovery from interrupted or crashed sessions.

## Steps

1. **Read active iteration files**: `planning/active/log-iteration.md`, `plan-iteration.md`, `new-iteration.md`. If no log exists, report "No active iteration to recover."

2. **Find last known position**: Parse the log for completed steps (✓), checkpoints (CHECKPOINT), blocked/failed steps (⏸, ✗). Determine the current/next step.

3. **Categorize the situation**:
   - **Clean checkpoint**: Last entry is a checkpoint, clear next steps. Easy recovery.
   - **Mid-step interruption**: Step started but not completed. Needs validation.
   - **Blocker**: Last step marked blocked/failed. Requires resolution.
   - **Unclear state**: Log incomplete or ambiguous. Needs investigation.

4. **Present recovery summary**:
   - Progress: X of Y steps completed
   - Last completed step and timestamp
   - Current/next step and what it involves
   - Recovery options based on situation

5. **Ask user how to proceed** via AskUserQuestion:
   - Resume from next step (run `/implement-iteration`)
   - Validate current state first
   - Resolve blocker
   - Checkpoint and reassess (`/checkpoint-iteration`)
   - Start the current step over

6. **Output**: Clear summary of where they are and what to do next.

## Notes

- Check git status for uncommitted changes if situation is unclear.
- If no checkpoint existed, suggest using `/checkpoint-iteration` more often going forward.
