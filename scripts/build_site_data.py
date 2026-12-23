#!/usr/bin/env python3
"""Rebuild skills-data.json, the website's card data, from the SKILL.md files.

Names, descriptions and the agent-invoked flag come from each file's
frontmatter, so the site cannot drift from the skills. Run it after changing
any skill. Edit STARRED to choose the cards at the top, in order.
"""

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
STARRED = [
    "orchestrate",
    "figures-and-slides",
    "unslop",
    "msu-dminer-fleet",
    "file-pr",
    "leaving-pr-comments",
    "academic-humanizer",
    "latex",
]
CLOUDFLARE = {
    "agents-sdk", "cloudflare", "cloudflare-email-service", "cloudflare-one",
    "cloudflare-one-migrations", "durable-objects", "sandbox-sdk",
    "turnstile-spin", "web-perf", "workers-best-practices", "wrangler",
}
IMPORTED = {"academic-humanizer", "markitdown-converter"}


def field(frontmatter: str, name: str) -> str:
    match = re.search(rf"^{name}:[ \t]*(.*(?:\n[ \t]+.*)*)", frontmatter, re.MULTILINE)
    text = re.sub(r"^[|>][+-]?\s", "", match.group(1)) if match else ""
    return " ".join(text.split()).strip("\"'")


def category(folder: str) -> str:
    if folder in CLOUDFLARE:
        return "cloudflare"
    if folder == "anthropics-skills":
        return "anthropic"
    if folder in IMPORTED or folder in {"mattpocock-skills", "research-paper-writing-skills"}:
        return "engineering"
    return "custom"


cards = []
for path in sorted((REPO / "skills").rglob("SKILL.md")):
    relative = path.relative_to(REPO)
    if "deprecated" in relative.parts or "template" in relative.parts:
        continue
    frontmatter = path.read_text(encoding="utf-8").split("---\n", 2)[1]
    name = field(frontmatter, "name") or path.parent.name
    kind = category(relative.parts[1])
    card = {
        "id": name,
        "name": name,
        "path": relative.as_posix(),
        "desc": field(frontmatter, "description"),
        "category": kind,
        "is_auto": field(frontmatter, "disable-model-invocation") != "true",
        "is_custom": kind == "custom",
        "is_starred": name in STARRED,
    }
    if repository := field(frontmatter, "repository"):
        card["repository"] = repository
    cards.append(card)

missing = set(STARRED) - {card["name"] for card in cards}
if missing:
    raise SystemExit(f"STARRED names with no skill: {sorted(missing)}")
cards.sort(key=lambda c: (STARRED.index(c["name"]) if c["is_starred"] else len(STARRED), c["name"]))
(REPO / "skills-data.json").write_text(json.dumps(cards, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{len(cards)} skills, {len(STARRED)} starred")
