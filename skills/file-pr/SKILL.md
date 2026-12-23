---
name: file-pr
description: When the user asks to file, open, create or submit a PR.
---

# File PR

Check whether a PR for this branch already exists. Review the diff locally against the base branch (usually `origin/main`) to verify it matches the goal.

Follow the repository's PR title conventions from recently merged PRs and Git history. Write a concise title that explains why the change matters:

- Bad: `perf(server): negotiate permessage-deflate on the websocket`
- Good: `perf(server): cut websocket frame size by 70%+ with gzipping`

Open the description with the problem from the user's prompt, then briefly state the solution. Do not lead with an inventory of code changes:

- Bad: `Removed implicit workspace carry-over from every "new thread" entry point... Deleted buildContextualThreadOptions, startNewThreadInProjectFromContext...`
- Good: `My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.`

End the description with the public model name and harness that made the changes, for example `Created with <model> in <harness>.` Include any subagent models that wrote part of the change. Use the model name reported by the harness. If unavailable, name the harness without guessing a model.

Check the title, description, quotes, and attachments for secrets and private details before submitting.

Open a real PR rather than a draft so review bots run. If `gh pr create` fails due to a GraphQL rate limit, create it via REST:

```bash
gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>
```

If the user asked to babysit the PR, continue with the `babysit-pr` skill. Do not post a follow-up PR comment unless it serves the user's request. When a comment is needed, use the `leaving-pr-comments` skill.
