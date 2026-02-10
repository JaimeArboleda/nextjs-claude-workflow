#!/usr/bin/env python3
"""
Consistency check for iteration files.

Verifies that:
1. All files in planning/history/iteration-XXX/ have "Iteration XXX" in their first heading.
2. All files in planning/active/ have the correct next iteration number in their first heading.
"""

import os
import re
import sys
import glob


def find_first_heading(filepath):
    """Extract the first markdown heading from a file."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("# "):
                    return line
    except (IOError, UnicodeDecodeError):
        pass
    return None


def get_iteration_folders(history_path):
    """Get sorted list of iteration folders."""
    pattern = os.path.join(history_path, "iteration-*/")
    folders = glob.glob(pattern)
    # Also try without trailing slash for Windows compatibility
    if not folders:
        pattern = os.path.join(history_path, "iteration-*")
        folders = [f for f in glob.glob(pattern) if os.path.isdir(f)]
    folders.sort()
    return folders


def extract_iteration_number(folder_name):
    """Extract the iteration number from a folder name like 'iteration-003'."""
    match = re.search(r"iteration-(\d+)", folder_name)
    if match:
        return match.group(1)
    return None


def check_heading_contains_iteration(heading, iteration_num):
    """Check if a heading contains the expected iteration number."""
    if heading is None:
        return False
    # Look for "Iteration XXX" pattern in the heading
    pattern = rf"Iteration\s+{iteration_num}"
    return bool(re.search(pattern, heading))


def main():
    errors = []
    warnings = []
    checks_passed = 0
    checks_total = 0

    history_path = os.path.join("planning", "history")
    active_path = os.path.join("planning", "active")

    # --- Check 1: History files ---
    if os.path.isdir(history_path):
        folders = get_iteration_folders(history_path)
        for folder in folders:
            iter_num = extract_iteration_number(os.path.basename(folder))
            if iter_num is None:
                warnings.append(f"Could not parse iteration number from: {folder}")
                continue

            md_files = glob.glob(os.path.join(folder, "*.md"))
            for md_file in md_files:
                checks_total += 1
                heading = find_first_heading(md_file)
                rel_path = os.path.relpath(md_file)

                if heading is None:
                    errors.append(f"FAIL: {rel_path} — no heading found")
                elif check_heading_contains_iteration(heading, iter_num):
                    checks_passed += 1
                else:
                    errors.append(
                        f"FAIL: {rel_path} — expected 'Iteration {iter_num}' in heading, "
                        f"got: {heading}"
                    )
    else:
        warnings.append("No planning/history/ directory found")

    # --- Check 2: Active files ---
    if os.path.isdir(active_path):
        active_md_files = glob.glob(os.path.join(active_path, "*.md"))
        if active_md_files:
            # Determine expected iteration number
            if os.path.isdir(history_path):
                folders = get_iteration_folders(history_path)
                if folders:
                    last_num = extract_iteration_number(os.path.basename(folders[-1]))
                    if last_num is not None:
                        expected_num = f"{int(last_num) + 1:03d}"
                    else:
                        expected_num = "001"
                else:
                    expected_num = "001"
            else:
                expected_num = "001"

            for md_file in active_md_files:
                checks_total += 1
                heading = find_first_heading(md_file)
                rel_path = os.path.relpath(md_file)

                if heading is None:
                    errors.append(f"FAIL: {rel_path} — no heading found")
                elif check_heading_contains_iteration(heading, expected_num):
                    checks_passed += 1
                else:
                    errors.append(
                        f"FAIL: {rel_path} — expected 'Iteration {expected_num}' in heading, "
                        f"got: {heading}"
                    )

    # --- Output ---
    print("=" * 60)
    print("ITERATION CONSISTENCY CHECK")
    print("=" * 60)

    if warnings:
        for w in warnings:
            print(f"  WARNING: {w}")
        print()

    if checks_total == 0:
        print("  No files to check.")
        print("=" * 60)
        sys.exit(0)

    print(f"  Checked: {checks_total} files")
    print(f"  Passed:  {checks_passed}")
    print(f"  Failed:  {len(errors)}")
    print()

    if errors:
        print("ERRORS:")
        for e in errors:
            print(f"  {e}")
        print()
        print("=" * 60)
        sys.exit(1)
    else:
        print("  All checks passed.")
        print("=" * 60)
        sys.exit(0)


if __name__ == "__main__":
    main()
