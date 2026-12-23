---
name: unslop
description: Whenever you write prose someone will read, or the user says text sounds like AI.
---

Edit text to remove AI patterns. Preserve meaning and match the intended tone.

## Process

1. Scan for the numbered patterns below.
2. Rewrite the text.
3. Ask "What makes this obviously AI generated?" and fix any remaining tells.

## Patterns

Rule numbers are stable IDs cited by other skills. Removed rules leave gaps.

### Content

3. Superficial -ing phrases. Delete or ground phrases like "highlighting...", "ensuring...", "reflecting...", "showcasing...", and "fostering...".
5. Vague attributions. Name the source or delete "Experts believe", "Industry reports suggest", and "Some critics argue".

### Language

7. AI vocabulary. Replace with plain words: additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant.
8. Fancy copulas. Replace "serves as", "stands as", "boasts", and "features" with "is" or "has".
9. "Not just X, but Y." State the point directly instead.
10. Rule of three. Do not force ideas into groups of three. Use the natural count.
11. Synonym cycling. Pick one term per referent and repeat it instead of cycling synonyms.
12. False ranges. Replace "from X to Y" with a direct list when X and Y do not sit on a real scale.

### Style

13. Em dashes. Remove all em dashes. Use periods or commas only, with no parentheses, en dashes, or hyphen-as-dash substitutes.
14. Colon overuse. Use colons only before lists or examples, not as mid-sentence connectors. Rewrite comparison framing into a direct sentence.
15. Boldface overuse. Do not bold every proper noun or acronym.
16. Inline-header lists. Convert bold label-and-colon headers that restate the line (such as `**Performance:** Performance improved...`) to prose. A bold lead-in ending in a period followed by new detail (such as `**Schema in TypeScript.** Tables live in one file.`) is fine.
17. Title case headings. Use sentence case.
18. Decorative emojis. Remove them from headings and bullets.
19. Curly quotes. Replace them with straight quotes.

### Communication artifacts

20. Chatbot phrases. Remove "I hope this helps!", "Let me know if...", "Of course!", "Certainly!", and "Found the smoking gun!".
22. Sycophantic tone. Remove "Great question! You're absolutely right!" and answer directly.

### Filler

23. Filler phrases. Replace "In order to" with "To". Replace "Due to the fact that" with "Because". Delete "It is important to note that".
24. Excessive hedging. Replace stacks like "could potentially possibly be argued that it might" with "may".
25. Generic conclusions. Delete lines like "The future looks bright." and state specific plans or facts.

### Jargon

26. Abstract metaphor nouns. Replace with concrete words: substrate ("base"), wedge ("add"), vector ("way" or "method"), locus, vantage, nexus, primitive (as noun), harness (as metaphor), surface (as in "API surface"), bedrock, scaffolding (as metaphor), modality, paradigm, gold-plating ("more than the job needs"), ratchet (the mechanism's real name or "a limit that only tightens"), evacuate ("move out"), endgame ("the last phase"), north star, flywheel.
27. Say what it does, not how it feels. Replace vague feelings with a mechanism or number (for example, "a column rename fails the build"). Cut any sentence that could appear unchanged in another project's docs.
28. Dense sentences. Split or shorten any sentence the reader must backtrack to parse. Keep one idea per sentence.
29. Active voice. Name the actor instead of writing "is/are/was/were + past participle" (for example, "the loader parses the file"). Use passive voice only when the actor is unknown or irrelevant.
30. Adverbs. Cut adverbs propping up weak verbs and use a stronger verb or measured value (for example, replace "significantly improves" with the measured delta).
31. Plain words. Replace "utilize" and "leverage" with "use", "facilitate" with "help", "numerous" with "many", and "in the event that" with "if".
32. Mannered prose. Replace aphorisms, rhetorical fragments, personified code, figurative verbs, and stock framing with literal statements (for example, "a dial worth turning" becomes "a parameter worth varying"). Rule 26 covers metaphor nouns.
33. Over-compression. Write whole sentences with articles and verbs. Spell out arrows and abbreviations (for example, "Parser rejects bad date -> exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing.").
