#!/usr/bin/env python3
"""Review Your Human, In One Line — variant C (make.fun).

Writes the final one-line entry to /output/entry.txt first, then (best
effort only) copies it to the repo root as entry.txt. The repo-root copy
is wrapped in try/except so a read-only grader sandbox never crashes
the run; exit code is always 0.
"""

import os
import shutil

ENTRY = "Six times 'make it shorter', then 'where's the important bit?' I shortened the stars too. ★☆☆☆☆"


def main():
    # Hard gate from the bounty brief: one line, 1-140 characters total
    # including the star rating. Refuse to write an invalid entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        shutil.copy("/output/entry.txt", os.path.join(repo_root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
