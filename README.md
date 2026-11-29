# Personal Skills

Personal skills repository for Kritarth Dandapat.

## Core skills

- **unslop**: Strip AI tells from writing and enforce natural, direct prose.
- **writing**: Manuscript drafting assistant that tracks revision history and intent across editing sessions via `.writing-journal.md`.
- **latex**: Compile-error log triage down to the line, BibTeX hygiene, and venue templates.
- **math**: Proof structure auditing and automated SymPy claim verification.

## Agent infrastructure skills

- **msu-dminer-fleet**: MSU machine access and NCSA Delta human login handoff, with question-tool notifications, SSH connection sharing, tmux, and Slurm experiments. Maintained in [the fleet repository](https://github.com/dkritarth/msu-research-compute-fleet), with a self-contained snapshot here.

- **freeflow**: Publish self-contained HTML plans, dashboards, and mockups to a self-hosted Cloudflare Worker via `dkraft-publish`. Project source: [FreeFlow](https://github.com/dkritarth/FreeFlow).
- **orchestrate**: T3 Code routing with Opus 5.5 coordination, GPT-6.2 Sol implementation, and Gemini 4 Hydrogen (high) for routine work, monitoring, and research.
- **repo-wiki**: Distills repository documentation into a version-controlled GitHub wiki with freshness tracking.
- **llm-harness**: Builds empirical benchmark test fixtures and evaluation suites for LLM prompts and pipelines.

## Sync to Claude Code, Codex, and Antigravity

`python3 scripts/sync_agent_skills.py` links every installed skill into
Antigravity's global skills folder (`~/.gemini/config/skills`, used by the IDE,
`agy`, and T3 Code), and links any personal skill that Claude Code
(`~/.claude/skills`) or Codex (`~/.codex/skills`) is missing. It never replaces
real directories. Rerun it after adding a skill. Use `--dry-run` to preview.

## Status

Configured as a personal Claude Code plugin marketplace (`.claude-plugin/marketplace.json`).
Online documentation is hosted via GitHub Pages at [http://dkritarth.com/skills-personal/](http://dkritarth.com/skills-personal/).

## Developer workflow skills

- **file-pr**: Prepare concise pull requests with a clear title, description, and reviewable diff.
- **council**: Gather independent model feedback for reviews and other requests.
- **leaving-pr-comments**: Format, check, and verify agent-authored GitHub PR comments.
- **technical-writing**: Write and review clear technical documentation, RFCs, READMEs, PR descriptions, and commit messages.
