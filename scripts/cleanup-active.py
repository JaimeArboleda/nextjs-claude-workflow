#!/usr/bin/env python3
"""
Clean up the planning/active/ directory.

Removes iteration files after they've been archived to history.
Cross-platform replacement for rm commands.

Usage:
    python scripts/cleanup-active.py
"""

import os
import sys


def main():
    active_path = os.path.join("planning", "active")
    files_to_remove = [
        "new-iteration.md",
        "plan-iteration.md",
        "log-iteration.md",
    ]

    removed = []
    for filename in files_to_remove:
        filepath = os.path.join(active_path, filename)
        if os.path.isfile(filepath):
            os.remove(filepath)
            removed.append(filename)

    if removed:
        print(f"Cleaned up: {', '.join(removed)}")
    else:
        print("No active files to clean up.")

    # Verify directory is empty (except for any unexpected files)
    if os.path.isdir(active_path):
        remaining = os.listdir(active_path)
        if remaining:
            print(f"Note: These files remain in planning/active/: {', '.join(remaining)}")
        else:
            print("planning/active/ is now empty.")


if __name__ == "__main__":
    main()
