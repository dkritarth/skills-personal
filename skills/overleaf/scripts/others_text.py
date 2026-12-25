#!/usr/bin/env python3
"""Show every change that falls outside the user's own colour tag.

Usage: others_text.py <checkout> <tag> [<tag> ...] [--base origin/main]
Example: others_text.py overleaf-shared changedbyMe added

Removes each \\tag{...} span from the base version and from the working copy,
then compares what is left. Prints nothing but "OK" when only the user's text
changed. Exits 1 and prints the differences otherwise.
"""

from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
from pathlib import Path


def strip_tags(text: str, tags: list[str]) -> str:
    pattern = re.compile(r"\\(?:" + "|".join(map(re.escape, tags)) + r")\s*\{")
    kept, position = [], 0
    while match := pattern.search(text, position):
        kept.append(text[position : match.start()])
        depth, i = 1, match.end()
        while i < len(text) and depth:
            if text[i] == "\\":
                i += 2
                continue
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        position = i
    return "".join(kept) + text[position:]


def sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.!?}]) ", " ".join(text.split()))


def git(checkout: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(checkout), *args], capture_output=True, text=True, check=True
    ).stdout


parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("checkout", type=Path)
parser.add_argument("tags", nargs="+")
parser.add_argument("--base", default="origin/main")
args = parser.parse_args()

changed = False
for name in git(args.checkout, "diff", "--name-only", args.base, "--", "*.tex").split("\n"):
    if not name:
        continue
    exists = subprocess.run(
        ["git", "-C", str(args.checkout), "cat-file", "-e", f"{args.base}:{name}"],
        capture_output=True,
    )
    before = git(args.checkout, "show", f"{args.base}:{name}") if exists.returncode == 0 else ""
    path = args.checkout / name
    after = path.read_text(encoding="utf-8") if path.exists() else ""
    diff = [
        line
        for line in difflib.unified_diff(
            sentences(strip_tags(before, args.tags)),
            sentences(strip_tags(after, args.tags)),
            lineterm="",
            n=0,
        )
        if line[:1] in "+-" and line[:3] not in ("+++", "---") and line[1:].strip()
    ]
    if diff:
        changed = True
        print(f"== {name}")
        print("\n".join(diff))
if not changed:
    print("OK: only text inside the given tags changed.")
sys.exit(changed)
