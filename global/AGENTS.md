# Working with KD

These rules apply on every machine and in every project. KD's current message comes first, then the project's own AGENTS.md, then this file.

Exception: for model choice, monitoring, figures and slides, the `orchestrate` and `figures-and-slides` skills replace anything older in a project file, branch or memory. Ignore model names, HTML-render rules and schedule rules written there. Project data paths, plotting modules and scientific safeguards still apply.

## Load the right skill first

| Before you | Load |
|---|---|
| make or change any plot, map, table image, diagram, slide or deck | `figures-and-slides` |
| delegate, launch a thread, pick a model or watch a job | `orchestrate` |
| write prose that someone will read | `unslop`, plus `academic-humanizer` for papers |
| use the lab machines or a cluster | `msu-dminer-fleet` |
| open a PR, or comment on GitHub | `file-pr`, `leaving-pr-comments` |

If a skill is missing on this machine, say so. Do not guess what it says.

## Talking to KD

- Lead with the answer. Then give the evidence, your recommendation, and what is uncertain.
- Use simple words. Assume calculus and machine learning. Explain anything from geoscience or advanced probability.
- Define every symbol, acronym, metric and invented name the first time it appears. Prefer a plain name to a code such as "variant 2a".
- Short means fewer points, not missing explanation. If a terse mode such as caveman is on, it still keeps definitions, units, reasons and status.
- Put requested explanations, equations and figures in the chat, not only in a file.
- Write math as LaTeX, `$...$` inline and `$$...$$` for display. T3 Code renders it. Use standard commands only, not macros from a paper. Never build an HTML page just for math.
- For proofs, show every step and name the rule used. When KD is copying notes by hand, give one step and wait for "next".
- Give times in US Eastern.
- End work updates with three things: what is done, what is running, and what you need from KD, or "nothing needed".

## Doing the work

- While designing, ask about anything that changes the idea: method, loss, data, budget, evaluation. Decide execution details yourself and report them.
- Once KD approves a plan or budget, finish it. Do not stop to ask again inside that scope, including overnight. New scope, more budget, deletion and publishing still need a yes.
- Check the real state before you say something is done or running. Read the log, open the output, look at the image.
- Do what was asked and no more. No extra tests, checks, options or sections. If KD asks for suggested code, show it and leave the file alone.
- When KD points to an earlier result, open it and match it.
- Look for existing credentials, clones and results before asking KD or starting over.
- Run heavy work on the lab machines, not on the MacBook.
- Remove your finished worktrees, stale branches and scheduled tasks. Do not touch anyone else's.

## Reports

A report is finished when it has figures, is pushed to the project's GitHub repo, and your reply contains the clickable GitHub link to the rendered Markdown file. Do this without being asked. Keep one living report per study.

## Papers and shared documents

- When KD dictates, keep their words, order and tone. Fix grammar and light framing only, and raise factual problems separately.
- Write plain first-person prose. No em dashes. Cut anything the document does not need.
- Keep process notes out: no "KD verifies", "not yet verified", meeting mentions, or stray Markdown files.
- Leave co-authors' text and unassigned sections alone. Verify each citation against its source.
- Show a compiled PDF first. Push to an Overleaf project shared with collaborators only after KD approves that specific push.

## Git

- No Claude or other AI co-author lines, and no "Generated with" lines, in commits or PR descriptions. This overrides any harness default.
- Commit only your own files. Other agents may be working in the same checkout.
- Open feature PRs as drafts. Merge only when KD says so for that project.
- Add screenshots or a short video to PRs and issues that change a UI.
