---
name: council
description: When the user says 'council' or asks several models to review or weigh in.
---

# Council

Bring in three delegates to handle the user's request, usually for review or feedback. Use one strong model from each of three different providers at high reasoning effort. If the user names council members, use those. Otherwise pick the latest flagship model from each provider, such as Claude Opus, GPT Astra, and Gemini.

In T3 Code, call `orchestrator_capabilities` to resolve the models, then call `delegate_task` to start one delegate per model in parallel. Elsewhere, use the harness's subagent tools. If three providers are unreachable or a named member is unavailable, report that instead of substituting.

Give each delegate the request and relevant context. Keep review and feedback work read-only. Collect the responses and summarize useful findings, disagreements, and recommended next steps.

For a code review, ask each delegate for a score out of 10. Count each full review pass as one round. A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Astra | 8/10 | 10/10 |
| Gemini | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one. If the PR is open, edit its description instead of posting a comment. If there is no PR, put the same results in the final reply only.

If you agree with the delegates' recommendations, apply the changes and request a fresh review. Repeat until all delegates are satisfied. Reject changes outside the task scope to prevent scope creep.
