---
name: repo-wiki
version: 0.2.0
description: When the user asks to create or update a GitHub wiki for a repo.
allowed-tools: [Read, Grep, Glob, Bash, Write, Edit]
---

# Repo-Wiki

A GitHub wiki is a separate Git repository at `<repo-url>.wiki.git`. Store pages as Markdown files at the wiki root. Filenames become page titles (for example, `Architecture.md` displays as "Architecture"). Enable wikis before cloning with `gh repo edit --enable-wiki`.

## 1. Read source files

Read existing documentation in this order:
1. `CLAUDE.md` and `AGENTS.md`
2. `README.md` and `docs/`
3. `ARCHITECTURE.md` and `PLAN.md`
4. Package manifests (`package.json`, `Cargo.toml`, `pyproject.toml`) and directory layout

Ground every statement in source files. Do not invent conventions or unverified facts.

## 2. Clone the wiki

```bash
git clone https://github.com/<owner>/<repo>.wiki.git /tmp/wiki
```

If cloning fails with HTTP 404, confirm wikis are enabled on the remote and initialize `Home.md` through the GitHub web UI or API.

## 3. Write pages

Create or update these root pages:
- `Home.md`: project summary, quick reference links, page directory, and source commit hash.
- `Architecture.md`: component layout, data flow, and directory structure.
- `Setup.md`: prerequisites, installation steps, build commands, and test suites.
- `Conventions.md`: code style, commit rules, and branch workflows.

## 4. Commit and push

Review the diff, then commit and push to the wiki remote:

```bash
git -C /tmp/wiki add -A
git -C /tmp/wiki commit -m "docs: update wiki from commit <sha>"
git -C /tmp/wiki push origin master
```
