---
name: technical-writing
description: When the user asks to write or review docs, a README, an RFC, a PR description or a commit message.
---

# Technical writing

Write so a tired engineer understands on the first read.

Three rules govern every layer below:
- Cut every word that does no work.
- Use the short, everyday word ("use", "help", "do"), unless a longer word buys precision.
- If a rule makes a sentence worse, fix the sentence another way or leave it alone.

Use real symbol, file, flag, and command names from the codebase. Do not invent jargon or metaphors. Propose any new metaphor offender and its replacement as a diff for `unslop`'s abstract-metaphor rule in your reply, and do not edit `unslop`.

## Vary the rhythm

Mix sentence lengths intentionally. Use short sentences to land points and longer ones to carry a fact with its condition or consequence. Split sentences carrying two thoughts, and keep long sentences carrying one. State a view where the mode allows it (explanation weighs trade-offs; reference stays dry). Give concrete specifics instead of sterile generalities.

## Pick the mode first (Diataxis)

Assign each document one mode using two questions: does it inform action or understanding, and does it serve learning or work?

| | Learning | Work |
|---|---|---|
| Action | Tutorial | How-to |
| Understanding | Explanation | Reference |

Do not mix modes. Split content and link instead. Before writing or reviewing a doc in one of these modes, read [references/diataxis.md](references/diataxis.md). PR descriptions and commit messages skip Diataxis.

## Reader and structure rules

- Address the reader as "you" in the present tense. Use "will" only for things that happen later.
- Name the actor in active voice. Use passive only when the actor is unknown or beside the point.
- Write instructions as commands and state facts plainly. Never write "should be done".
- Put conditions and warnings before the instruction they guard. Put the common case first and exceptions after.
- Do not use buzzwords, figurative language, "please", "simply", "easy", or "quickly" in procedures.
- Do not pre-announce future features. Do not start consecutive sentences with the same phrase.
- Write link text that names the destination, never "click here". Prefer a sentence of context on the page over an external link.
- Write sentence-case headings that carry the point (bare verb phrase for tasks, noun phrase for concepts). Use one h1 per page and do not skip levels.
- Use numbered lists for sequences and bullets for everything else. Introduce each list with a complete sentence and keep items parallel.
- Put code in code font and UI elements in bold. Use serial commas. Drop "etc." and state up front when a list is partial.

## Sentence clarity rules

- Put one instruction or one thought in each sentence. Split instructions past about 20 words and other sentences past about 25 words.
- Keep "the" and "a" so noun phrases stay unambiguous. Repeat articles in a series when two items could merge.
- Give each word one meaning and pick one word per action across the document.
- Avoid "-ing" words where you can.
- Keep "only" and "not" next to the word they modify.
- Break up long noun strings (for example, "the script that checks the proto-import budget").
- Point every "it", "they", and "this" at one clear noun, repeating the noun when unsure. Never use "this" or "which" for a whole clause.
- Keep verbs in every clause and keep structural words like "that".
- Use "both...and", "either...or", and "if...then" to prevent grouping ambiguity.
- Use periods instead of semicolons. Replace each em dash with a new sentence.
- Make parenthetical text a full grammatical unit or its own sentence. Do not write "(s)".
- Do not use slashes. Write "a, b, or both" instead of "a/b" or "and/or".
- Skip idioms, colloquialisms, Latin abbreviations, and metaphors.

## Voice and repo specifics

- Apply the `unslop` skill to every document you touch.
- Write PR descriptions and commit messages as briefings a reviewer can read in under a minute. Link swarm logs, SHA lists, and metric tables instead of pasting them.
- Leave product UI strings to the product's copy guidelines.
- Indent code snippets with tabs. Use real paths. Verify every count and tree claim at the commit that lands it, and include the command that regenerates it.

## Worked example

Before:
> Configuration of the proto import ratchet budget script parameters is performed via budget.json. Note that it's important to remember that running with --write, which updates the committed budget to reflect the current count, should only be done when lowering it. If exceeded, CI fails.

After:
> `budget.mjs` reads the committed budget from `budget.json` and counts the files that import protos. If the count exceeds the budget, CI fails. Run `budget.mjs --write` only to lower the budget.
