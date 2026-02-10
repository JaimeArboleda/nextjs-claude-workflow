#!/usr/bin/env python3
"""
Get the next iteration number.

Scans planning/history/ for iteration-XXX folders and prints the next number.
Cross-platform replacement for the bash one-liner.

Usage:
    python scripts/get-next-iteration.py
    # Output: 003 (or 001 if no history)
"""

import os
import re
import glob
import sys


def main():
    history_path = os.path.join("planning", "history")

    if not os.path.isdir(history_path):
        print("001")
        sys.exit(0)

    pattern = os.path.join(history_path, "iteration-*")
    folders = [f for f in glob.glob(pattern) if os.path.isdir(f)]

    if not folders:
        print("001")
        sys.exit(0)

    numbers = []
    for f in folders:
        match = re.search(r"iteration-(\d+)", os.path.basename(f))
        if match:
            numbers.append(int(match.group(1)))

    if not numbers:
        print("001")
        sys.exit(0)

    next_num = max(numbers) + 1
    print(f"{next_num:03d}")


if __name__ == "__main__":
    main()
