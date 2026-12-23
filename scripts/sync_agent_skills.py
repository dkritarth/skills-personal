#!/usr/bin/env python3
"""Expose every installed skill to Claude Code, Codex, and Antigravity.

Sources, in priority order (first skill with a given name wins):
  1. this repository's skills/        (the personal, version-controlled copy)
  2. ~/.claude/skills
  3. ~/.codex/skills
  4. ~/.agents/skills
  5. ~/.claude/plugins/marketplaces/* (enabled plugin skills, e.g. agent-skills)

Targets:
  ~/.gemini/config/skills   Antigravity global skills (IDE, agy CLI, T3 Code).
                            Gets a symlink for every skill found. Antigravity only
                            scans one level deep, so nested collections
                            (mattpocock-skills, anthropics-skills, ...) are
                            flattened into one link per SKILL.md.
  ~/.claude/skills          Gets links only for personal skills it is missing.
  ~/.codex/skills           Same.

Existing real directories are never replaced. Symlinks this script made earlier
that now point at missing paths are removed. Run with --dry-run to preview.
"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

HOME = Path.home()
REPO_SKILLS = Path(__file__).resolve().parents[1] / "skills"
SOURCES = [
    REPO_SKILLS,
    HOME / ".claude" / "skills",
    HOME / ".codex" / "skills",
    HOME / ".agents" / "skills",
    HOME / ".claude" / "plugins" / "marketplaces",
]
ANTIGRAVITY = HOME / ".gemini" / "config" / "skills"
PERSONAL_TARGETS = [HOME / ".claude" / "skills", HOME / ".codex" / "skills"]
SKIP_DIRS = {".git", ".system", ".trash", "node_modules", "synced", "imported-claude"}
MAX_DEPTH = 5
# Unused skills. They are never linked or shown on the website, and
# install_machine.py moves leftover copies to a backup folder. To bring one
# back, remove its name here and restore its folder from git history.
RETIRED = {
    # Caveman, which made replies too clipped to follow
    "cavecrew", "caveman", "caveman-commit", "caveman-compress",
    "caveman-discover", "caveman-evidence-review", "caveman-explore",
    "caveman-help", "caveman-learn", "caveman-manage", "caveman-optimize",
    "caveman-review", "caveman-setup", "caveman-stats",
    # Cloudflare
    "agents-sdk", "cloudflare-email-service", "cloudflare-one",
    "cloudflare-one-migrations", "durable-objects", "sandbox-sdk",
    "turnstile-spin", "web-perf",
    # Personal
    "llm-harness", "repo-wiki",
    # Anthropic collection
    "academy-guide", "algorithmic-art", "brand-guidelines", "claude-api",
    "doc-coauthoring", "internal-comms", "mcp-builder", "slack-gif-creator",
    "template-skill", "theme-factory", "web-artifacts-builder",
    # Matt Pocock collection
    "ask-matt", "claude-handoff", "git-guardrails-claude-code",
    "grill-with-docs", "implement", "implement-spec", "loop-me",
    "migrate-to-shoehorn", "retro", "scaffold-exercises",
    "setup-matt-pocock-skills", "setup-pre-commit", "setup-ts-deep-modules",
    "teach", "to-questionnaire", "to-spec", "to-tickets", "triage",
    "wait-what", "wayfinder", "wizard", "writing-beats", "writing-fragments",
    "writing-shape",
}
NAME_RE = re.compile(r"^name:\s*['\"]?([A-Za-z0-9_.:-]+)", re.MULTILINE)


def skill_name(skill_dir: Path) -> str:
    try:
        head = (skill_dir / "SKILL.md").read_text(encoding="utf-8", errors="ignore")[:2000]
    except OSError:
        return skill_dir.name
    match = NAME_RE.search(head)
    name = match.group(1) if match else skill_dir.name
    # Plugin-style names ("plugin:skill") are not valid directory names everywhere.
    return name.split(":")[-1]


def find_skills(root: Path) -> list[Path]:
    found: list[Path] = []
    if not root.is_dir():
        return found

    def walk(directory: Path, depth: int) -> None:
        if (directory / "SKILL.md").is_file():
            found.append(directory)
            return
        if depth >= MAX_DEPTH:
            return
        try:
            children = sorted(directory.iterdir())
        except OSError:
            return
        for child in children:
            if child.name in SKIP_DIRS or child.name.startswith("."):
                continue
            if child.is_dir():
                walk(child, depth + 1)

    walk(root, 0)
    return found


def collect() -> dict[str, Path]:
    skills: dict[str, Path] = {}
    for root in SOURCES:
        for skill_dir in find_skills(root):
            name = skill_name(skill_dir)
            if name in RETIRED:
                continue
            resolved = skill_dir.resolve()
            # Never point a target at a link that lives inside the Antigravity dir.
            if ANTIGRAVITY in resolved.parents:
                continue
            skills.setdefault(name, resolved)
    return skills


def link(target_dir: Path, name: str, source: Path, dry_run: bool) -> str:
    dest = target_dir / name
    if dest.is_symlink():
        if dest.resolve() == source:
            return "ok"
        if dest.exists():
            return "kept"  # user-made link to another copy; leave it
        if not dry_run:
            dest.unlink()
    elif dest.exists():
        return "kept"
    if not dry_run:
        target_dir.mkdir(parents=True, exist_ok=True)
        os.symlink(source, dest)
    return "linked"


def prune(target_dir: Path, dry_run: bool) -> list[str]:
    removed = []
    if not target_dir.is_dir():
        return removed
    for entry in target_dir.iterdir():
        if entry.is_symlink() and not entry.exists():
            removed.append(entry.name)
            if not dry_run:
                entry.unlink()
    return removed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    skills = collect()
    # Only top-level personal skills: nested collections (git submodules) are
    # already installed as whole directories in Claude and Codex.
    personal = {
        skill_name(d): d.resolve()
        for d in sorted(REPO_SKILLS.iterdir())
        if (d / "SKILL.md").is_file()
    }

    report: dict[str, dict[str, list[str]]] = {}
    plan = [(ANTIGRAVITY, skills)] + [(t, personal) for t in PERSONAL_TARGETS]
    for target_dir, wanted in plan:
        if target_dir in PERSONAL_TARGETS and not target_dir.parent.is_dir():
            continue  # tool not installed on this machine
        results: dict[str, list[str]] = {"linked": [], "ok": [], "kept": []}
        results["pruned"] = prune(target_dir, args.dry_run)
        for name, source in sorted(wanted.items()):
            results[link(target_dir, name, source, args.dry_run)].append(name)
        report[str(target_dir)] = results

    prefix = "[dry run] " if args.dry_run else ""
    for target_dir, results in report.items():
        print(f"{prefix}{target_dir}")
        for key in ("linked", "pruned"):
            if results[key]:
                print(f"  {key} ({len(results[key])}): {', '.join(results[key])}")
        print(f"  already present: {len(results['ok']) + len(results['kept'])}")


if __name__ == "__main__":
    main()
