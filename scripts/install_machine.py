#!/usr/bin/env python3
"""Set up or refresh personal skills and global agent rules on this machine.

1. Removes retired skills (RETIRED in sync_agent_skills.py) from every tool.
2. Replaces stale copies of personal skills in ~/.claude/skills and
   ~/.codex/skills with links to this repository. Old copies move to
   ~/.local/share/skills-backup/<timestamp>/ and are never deleted.
3. Runs sync_agent_skills.py, which links whatever is still missing.
4. Writes global/AGENTS.md into each tool's global instruction file, between
   the kd-rules markers. Text outside the markers is left alone.

Safe to run repeatedly. Use --dry-run to preview.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from sync_agent_skills import RETIRED

HOME = Path.home()
REPO = Path(__file__).resolve().parents[1]
SKILL_DIRS = [HOME / ".claude" / "skills", HOME / ".codex" / "skills"]
RULE_FILES = [
    HOME / ".claude" / "CLAUDE.md",
    HOME / ".codex" / "AGENTS.md",
    HOME / ".gemini" / "GEMINI.md",
    HOME / ".config" / "opencode" / "AGENTS.md",
]
ALL_SKILL_DIRS = SKILL_DIRS + [
    HOME / ".gemini" / "skills",
    HOME / ".gemini" / "config" / "skills",
    HOME / ".agents" / "skills",
]
BACKUP = HOME / ".local" / "share" / "skills-backup" / time.strftime("%Y%m%d-%H%M%S")
START, END = "<!-- kd-rules:start -->", "<!-- kd-rules:end -->"
# Maintained in its own private repository; the copy here is only a snapshot.
NOT_FROM_HERE = {"msu-dminer-fleet"}


def is_stale(copy: Path, source: Path) -> bool:
    """True when any file in the repository version is missing or different."""
    return any(
        not (copy / f.relative_to(source)).is_file()
        or (copy / f.relative_to(source)).read_bytes() != f.read_bytes()
        for f in source.rglob("*")
        if f.is_file()
    )


def set_aside(path: Path) -> None:
    """Remove a link, or move a real folder to the backup folder."""
    if path.is_symlink():
        path.unlink()
        return
    saved = BACKUP / path.relative_to(HOME).as_posix().lstrip(".")
    saved.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(saved))


def remove_retired(dry_run: bool) -> None:
    for directory in ALL_SKILL_DIRS:
        for name in sorted(RETIRED):
            path = directory / name
            if os.path.lexists(path):
                print(f"retire {path}")
                if not dry_run:
                    set_aside(path)


def replace_stale_copies(dry_run: bool) -> None:
    for source in sorted((REPO / "skills").iterdir()):
        if source.name in NOT_FROM_HERE or not (source / "SKILL.md").is_file():
            continue
        for directory in SKILL_DIRS:
            dest = directory / source.name
            if dest.resolve() == source.resolve() or not (dest.exists() or dest.is_symlink()):
                continue
            if dest.is_dir() and not is_stale(dest, source):
                continue
            print(f"replace {dest}")
            if dry_run:
                continue
            set_aside(dest)
            dest.symlink_to(source)


def write_rules(dry_run: bool) -> None:
    rules = (REPO / "global" / "AGENTS.md").read_text(encoding="utf-8").strip()
    block = f"{START}\n{rules}\n{END}"
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    for path in RULE_FILES:
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if pattern.search(old):
            new = pattern.sub(lambda _: block, old, count=1)
        else:
            new = f"{block}\n\n{old.lstrip()}".rstrip() + "\n"
        print(f"{'ok     ' if new == old else 'write  '} {path}")
        if new != old and not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(new, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    for directory in SKILL_DIRS:
        if not args.dry_run:
            directory.mkdir(parents=True, exist_ok=True)
    remove_retired(args.dry_run)
    replace_stale_copies(args.dry_run)
    command = [sys.executable, str(REPO / "scripts" / "sync_agent_skills.py")]
    subprocess.run(command + (["--dry-run"] if args.dry_run else []), check=True)
    write_rules(args.dry_run)


if __name__ == "__main__":
    main()
