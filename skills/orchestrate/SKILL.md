---
name: orchestrate
version: 3.1.0
description: When the user asks to delegate, orchestrate, use another model, start a new thread, get a second opinion, or monitor a job. Also before you pick a model or schedule a check yourself.
---

# Orchestrate

The user's current message overrides this file. Pass overrides on to children.

## Pick the model

| Work | Family | Provider | Effort |
|---|---|---|---|
| Lead threads, code, experiments, analysis, reports, figures, slides | Claude Opus | Claude | medium |
| Conversation, briefings, second opinions | GPT Astra | Codex | medium |
| Drafting papers, proposals, emails, posts; literature and web research | Gemini | Antigravity | high |
| Monitoring jobs, CI and queues | Claude Haiku | Claude | medium |

Resolve the version live every time:

1. Call `orchestrator_capabilities`, then again with `search` set to the family name, because the short list omits models.
2. Use the highest version listed. A long number ending an ID is a date: `claude-opus-4-5-20251101` is Opus 4.5. Gemini uses names: Helium replaced Hydrogen.
3. Set model and effort explicitly in `target`. Never reuse an ID from a file, memory or old thread.
4. Tell the user which model you used.

GPT models review code but do not write it. Gemini does not make figures, slides or analysis. If a family is missing or out of quota, try its other provider instances, then tell the user and name the closest option. Switch unasked only if the user already said to, or a monitor would stop.

## Delegate or not

Do small, urgent or conversational work yourself, including a single plot, diagram or edit. Delegate long runs, full reports, parallel work and reviews.

A brief gives the goal, paths, files the child owns, decisions already made, the reference to match, the skills to load, and the checks that prove it is done. Read the child's output before passing it on. Have a different family review important results, then fix the findings.

## Threads

- **Lead (CAPTAIN):** decisions and results only. No polling, schedules or logs. It starts with a status file: done, missing, to run, to verify, approvals needed.
- **New thread requested:** launch one in the right project and machine. Do not message an old one instead.
- **Title:** role and purpose, such as `Monitor: B4 training`.
- **Bloated thread:** offer to write the state to a file and continue in a fresh thread.
- **User returns after a gap:** say what the thread is for, what finished, what is running, and what you need.

Before watching any job longer than 30 minutes, read [references/monitoring.md](references/monitoring.md). For task IDs, waits, retries and missing tools, read [references/t3-protocol.md](references/t3-protocol.md).
