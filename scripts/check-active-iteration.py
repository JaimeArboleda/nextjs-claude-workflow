#!/usr/bin/env python3
"""
Check if there's an active iteration in progress.

Exits with code 1 if active iteration files exist (guard).
Exits with code 0 if safe to proceed.

Usage:
    python scripts/check-active-iteration.py
"""

import os
import sys


def main():
    active_path = os.path.join("planning", "active")
    files_to_check = {
        "new-iteration.md": "Items selected",
        "plan-iteration.md": "Plan created",
        "log-iteration.md": "Implementation in progress",
    }

    found = {}
    for filename, description in files_to_check.items():
        filepath = os.path.join(active_path, filename)
        if os.path.isfile(filepath):
            found[filename] = description

    if found:
        print("ACTIVE ITERATION DETECTED")
        for filename, description in found.items():
            print(f"  - {filename} ({description})")
        if "log-iteration.md" in found:
            print("\nWARNING: Implementation is in progress.")
            print("Run /finalize-iteration first, or confirm overwrite.")
        sys.exit(1)
    else:
        print("No active iteration. Safe to proceed.")
        sys.exit(0)


if __name__ == "__main__":
    main()
