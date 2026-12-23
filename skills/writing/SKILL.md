---
name: writing
version: 0.2.0
description: When the user resumes a paper, thesis or proof draft that spans sessions, or asks where the draft is heading.
license: MIT
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion]
---

# Writing

Track a manuscript's planned direction in `<draft-root>/.writing-journal.md`, committed in the paper repository.

## Journal rules

- Keep the file append-only. Do not edit past entries; append a new entry to correct an error.
- Follow [reference/journal-entry-template.md](reference/journal-entry-template.md): include an ISO-8601 UTC timestamp heading, one sentence on substantive structural or technical changes (not a diff dump), the reason, and concrete next steps testable in later sessions.
- Classify drift against recent git changes:
  1. Aligned: git changes match stated direction. Proceed to edits.
  2. Drifted: git changes diverge from stated direction. Alert the user and ask whether this is an intentional pivot before editing.
  3. No signal: the document is uncommitted or untouched in git since the last timestamp. Flag it as an unverified drift risk.

## Process

1. Check for `<draft-root>/.writing-journal.md`. If missing, run `scripts/init_journal.sh <draft-root>` and note that tracking starts now.
2. Run `scripts/gather_context.sh <manuscript-path> [n-commits]`. Inspect the journal and git history.
3. Present a trajectory brief comparing previous planned steps, actual git diffs, and alignment status before editing.
4. If drifted, ask the user whether to adopt the new direction or return to the original plan.
5. Apply the requested edits. Use `academic-humanizer` for prose, `latex` for build errors or bibliographies, and `math` for proof verification.
6. Run `scripts/append_entry.sh <draft-root> "<what>" "<why>" "<direction>"` with specific, testable next steps.
