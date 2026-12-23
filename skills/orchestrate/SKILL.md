---
name: orchestrate
version: 3.0.0
description: Choose which model does a piece of work and run delegates, lead (CAPTAIN) threads and monitor threads in T3 Code. Load before delegating, launching a thread, scheduling a check, or monitoring a job. Not needed for small tasks the current model can finish itself.
---

# Orchestrate for T3 Code

KD's current message overrides this file. Pass any override on to children.

## Pick the model

Routes name a model family, never a version.

| Work | Family | Provider | Effort |
|---|---|---|---|
| Lead threads, code, experiments, analysis, reports, figures, slides | Claude Opus | `claudeAgent` | `effort: medium` |
| Talking with KD, briefings, catch-up threads, second opinions | GPT Astra | `codex` | `reasoningEffort: medium` |
| Drafting prose: papers, proposals, emails, posts | Gemini | `antigravity_2`, then `antigravity` | `thought_level: high` |
| Literature and web research | Gemini | same | `thought_level: high` |
| Monitoring jobs, runs, CI and queues | Claude Haiku | `claudeAgent` | `effort: medium` |

### Resolve the latest version

1. Call `orchestrator_capabilities`. The short list can omit models, so also call it with `search` set to the family name (`opus`, `astra`, `gemini`, `haiku`).
2. Take the highest version in that family that the provider lists now. Example: with Opus 5.5 and 5.6 listed, use 5.6.
   - A long number at the end of an ID is a date, not a version. `claude-opus-4-5-20251101` is Opus 4.5, so it is older than Opus 5.6.
   - Gemini uses names. Helium replaced Hydrogen. If a newer name appears and you cannot tell which is newer, use Helium and mention it to KD.
3. Set the model and effort explicitly in `target`. Never copy a model ID from this repo, a memory, a brief or an older thread, because those go stale.
4. Name the model you resolved when you report the delegation.

### Limits

- GPT models do not write or edit code. Astra may review code and report findings.
- Gemini does not make figures, slides, analysis or experiment reports.
- If a family is missing or out of quota, tell KD and name the closest option. Switch without asking only when KD has already said to work around quota, or when a monitor would otherwise stop.

## Do it yourself or delegate

Do it yourself when the task is small, urgent or conversational, or when you already hold the context. One diagram, one plot and one edit are not delegations.

Delegate long runs, full reports, independent parallel work and reviews. A brief states the goal, why it matters, paths, files the child owns, what is already decided, the reference to match, and the checks that prove it is done. Tell the child to load `figures-and-slides` for visuals and `unslop` for prose.

Read the child's actual output before you pass it on. A child saying "done" is not evidence.

For important results, get a review from a different family than the author: Astra reviews Opus work, Opus reviews Gemini and Astra work. Fix the findings, then report the scores or objections to KD.

## Threads

- **Lead (CAPTAIN).** Holds decisions, logic and results. No polling, schedules or log dumps. On start it writes a status file: done, missing, to run, to verify, approvals needed, and where each item runs.
- **Separate work.** When KD asks for a new thread, launch one in the right project and on the right machine. Do not message an old thread instead.
- **Titles.** Say what the thread is for, with its role: `CAPTAIN: baselines`, `Monitor: B4 training`.
- **Polluted or very long thread.** Offer a handoff: write the state to a file, launch a fresh thread that reads it, then settle the old one.
- **KD returns after a gap.** Start with what the thread is for, what finished, what is running, and what you need from them.

## Monitoring

Read [references/monitoring.md](references/monitoring.md) before you watch any job longer than about 30 minutes. In short: a separate Haiku thread, one schedule, silence until something ends or breaks.

## Protocol

Task IDs, waits, retries, review rounds and missing MCP tools are covered in [references/t3-protocol.md](references/t3-protocol.md).
