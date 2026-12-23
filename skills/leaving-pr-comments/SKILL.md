---
name: leaving-pr-comments
description: When you are about to post a comment or review on a GitHub PR or issue.
---

# Leaving PR Comments

Prefix every agent-authored comment left on the user's behalf with this callout:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

Use the verified public model name and the user's name or GitHub login. If the harness hides the model name, use the harness name. Do not guess.

Keep the attribution inside the note and the reply outside it. Start the attribution line with the robot emoji. Do not add a horizontal rule, Setext underline, heading, signature footer, or second attribution.

Apply this format to top-level PR comments, inline review comments, replies to bots or reviewers, and explanations before resolving or dismissing feedback. Do not add it to PR descriptions, commit messages, or text the user explicitly asked to post verbatim without attribution.

Check the entire comment, including quoted text and attachments, for secrets and private details before posting.

Write directly:
- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Skip filler, canned thanks, and status narration.
- Separate verified facts from judgment.

Preview the final Markdown to check quoting and blank lines before posting. After posting, verify GitHub returned the comment or review URL. Resolve a review thread only after its reply posts successfully.
