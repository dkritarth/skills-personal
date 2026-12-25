# The paper's own AGENTS.md

Facts about one paper live in an `AGENTS.md` beside it, never in this skill, because this skill is public. Fill in what you can find from git, the preamble and earlier threads. Ask the user only for what is left.

Put it in the folder above the checkout when there are several checkouts, otherwise inside the checkout. Add a `CLAUDE.md` containing only `@AGENTS.md`. If they are inside the checkout, list both in `.git/info/exclude` so they cannot reach Overleaf. Do not use `.gitignore`, because co-authors would see it.

Keep it under a page. Replace a line when it goes out of date. Git already records what was pushed and when.

```markdown
# <Paper title>

## Overleaf
| Folder | Overleaf link | Who sees it |

## Preview
<the exact preview.sh command, with the fixed PDF path>

## Text and colours
<which sections are the user's, the user's colour tag, each co-author's tag, the placeholder macro>

## Decided
<title, method names, notation, length, venue, what is left out and why>

## Open
<questions waiting for the user or a co-author>
```

If the paper builds on Overleaf but not in `preview.sh`, write the workaround once as a small shell script beside the paper and pass it with `-f`. It runs in the scratch copy only.
