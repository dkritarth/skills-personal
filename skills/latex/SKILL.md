---
name: latex
version: 0.2.0
description: When a LaTeX build fails, or the user asks to fix LaTeX errors, check a .bib file or start from a venue template.
license: MIT
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
---

# LaTeX

Targeted assistance for LaTeX compilation triage, BibTeX hygiene, and venue formatting.

## Process

### 1. Compile log triage
Run the log parser against your build log:

```bash
python3 scripts/parse_log.py path/to/compile.log
```

The script tracks open TeX source files through nested parentheses and matches `!` error lines to source locations (`<file>:<line>: <message>`). Inspect the reported file and line directly before modifying code.

### 2. Bibliography validation
Audit reference files before compilation:

```bash
python3 scripts/bib_lint.py references.bib
```

Flags duplicated citation keys and reports entries missing fields mandated by standard BibTeX entry types (such as missing `author`, `title`, `journal`, or `year` in `@article`).

### 3. Venue templates
Use `templates/generic-article/main.tex` as a clean starting point, or adapt specific venue templates under `templates/<venue>-<year>/`. Keep macro definitions minimal and separate from main content.
