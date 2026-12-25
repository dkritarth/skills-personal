---
name: overleaf
version: 0.1.0
description: When the user works on a paper, report or other technical document that lives on Overleaf, such as pulling it, compiling it, asking what you think of a section, dictating text, editing it or pushing it.
---

# Overleaf papers

The user writes the paper. You pull it, compile it, clean up what they dictate, and tell them what is wrong or could be better. The user's message overrides this file. This file overrides `writing`, `academic-humanizer` and `research-paper-writing` where they disagree: take their writing advice, skip their audit lists and claim maps, and do not start a journal.

## Start

1. Read the `AGENTS.md` for the paper. It names the Overleaf projects, who owns which text, the colours, the preview command and what is already decided. If there is none, write it from [references/paper-file.md](references/paper-file.md).
2. Load `academic-humanizer` before you write or edit any sentence, `research-paper-writing` when you draft or restructure a section, `figures-and-slides` for a figure and `math` for a proof.
3. Fetch from Overleaf and merge new commits. Build the preview.
4. Reply with which Overleaf project this is, who changed what since last time, and the PDF link.

## One PDF per Overleaf project

Build with `scripts/preview.sh`, using the exact command in `AGENTS.md`. It always writes the same PDF, keeps build files out of the checkout, adds line numbers, and reports undefined citations and em dashes in new text. Link that PDF in every reply. Do not make another PDF for a section, a revision or a clean copy.

It also keeps the `.tex` and `.bib` files of every build in `.history` next to the PDF. When the user says "bring back the old one", restore from there. Figure files are not kept there, so when a figure leaves the text, leave its file in the folder.

## Work on one section at a time

1. **Give your opinion first.** When asked what you think, answer in chat and edit nothing. Give a score out of 10, what holds it back, and what you would change. If it was scored before, say whether it went up or down.
2. **Get the words from the user.** When they dictate, keep their words, order and tone, and fix the grammar. A sentence you know is false goes in as dictated, and the correction goes at the top of your reply. When a passage is about their own idea or experience and they have not dictated it, ask for the main points. Show new text as one continuous passage, not in pieces.
3. **Put agreed text in the local copy** of the project they named, in the user's colour if the paper uses colours, and rebuild. A direct request to edit counts as agreement. Work from the PDF after that, and point to page and line numbers.
4. **Change exactly what they point at.** They cite line numbers or paste lines from the PDF. Use `pdftotext -layout` to find them. When they say remove, remove it, drop citations nothing else uses, and mend the join.
5. **Report in a few bullets.** Put factual problems and your own ideas in a separate short list. They do not go into the text until the user says yes.

Ask before you drop a figure, table or section, or add a claim, example or section they did not mention.

## Other people's text

Edit only the user's own text. In a shared project that means text in their colour, or a passage they point at. Treat everything else as a co-author's, including text with no colour. If you find a typo there, mention it in the reply.

Before you show or push a shared paper, run `scripts/others_text.py <checkout> <user's colour tag>`. It prints every change outside the user's text. Undo those changes or ask about them.

Write a professor's title everywhere, including in macro names.

## How the text should sound

- Simple, frank and direct, the way the user dictates. Write "we". It is a paper, not a website or a guide.
- Clear before short. To shorten, cut tangents, extra examples and details a reader can look up. Do not pack two ideas into one sentence.
- Say why a section exists before what is in it.
- Explain a term in plain words the first time. Introduce every symbol in a sentence, then show the equation. "Consider a deterministic model as a function $f_\theta$ that predicts the next state from the previous two states" is right. "Deterministic model: a function $f_\theta$" is too compressed.
- No em dashes and no semicolons. Drop hyphens that are not needed: "white box attack", "single step model". Names keep theirs.
- Fewer, longer paragraphs in an introduction, with no bold lead-ins. Tell one story from start to end.
- No status notes such as "initial testing", "preliminary" or "not verified". A missing result is a short placeholder such as `[X\%]`. Never invent a number.
- Notes left in the file are in first person ("we need to decide"). They never name the user, an agent or a model.
- The main text says what a method is for, how it works in short, and what it achieves. Training details, proofs and extra results go in an appendix after the references.
- Every method has a figure, in the same design as the figures already there.

## Help from other models

Get wording suggestions from the family `orchestrate` lists for drafting papers. The user does not like how Claude Opus writes, so Opus checks facts, citations and logic only. If you are Opus, get new wording from that other family too, or write it yourself and say so when it is unavailable. Fixing the grammar of dictated text needs no second model.

Reviewers read and do not edit. Bring their points back as one short list, say which you agree with, and let the user pick. If the user asks you to fix everything at once, tell them the previous version is one step away.

## Push

Push nothing to any Overleaf project, private or shared, until the user has read the PDF and said to push. A yes covers only the sections and the project they named. If the project is not clear, ask.

1. Read `git status` and `git diff`. The checkout may hold edits the user has not approved.
2. Commit only the approved sections, with the figures and references they need. Use the colours in `AGENTS.md`, and drop struck-out text and draft macros. Only `.tex`, `.bib` and figure files go in. Notes, Markdown and the preview PDF stay local.
3. Fetch and merge. Never force. If other local edits block the merge, stash them and bring them back afterwards.
4. Rebuild the preview and run `others_text.py` again. Run it after the merge, or co-authors' new edits look like yours.
5. Push, then check that the remote commit matches yours. Link the Overleaf project, and say what went up and what stayed local.

When the user settles something about the paper, add it to its `AGENTS.md`, so they do not have to say it again.
