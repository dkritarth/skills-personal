---
name: academic-humanizer
version: 0.3.3
description: When the user asks to edit, polish or humanize a paper, thesis, rebuttal or grant proposal.
license: MIT
compatibility: claude-code codex morphmind opencode
allowed-tools: [Read, Write, Edit, Grep, Glob, AskUserQuestion]
---

# Academic Humanizer

Improve the clarity and scholarly voice of AI-assisted academic writing. Never invent, drop, or alter any number, result, equation, or citation key. Do not use this skill to evade AI-use disclosure.

Use this skill only for academic prose (paper sections, abstracts, rebuttals, related work, theses, and funding proposals), not blogs, marketing, or personal essays. Do not inject opinion, humor, or personal voice. Keep the neutral, precise, third-person plural ("we") voice where every claim earns its number, figure, or citation, and no verb is stronger than its evidence.

When editing a funding proposal (NSF, NIH, fellowship, or foundation), read [references/proposals.md](references/proposals.md) first. Proposals use vision plus claim-to-feasibility rules instead of the stricter paper trimming below.

## Process

1. Read the manuscript and any author writing sample. Note the document type (paper or funding proposal) and target venue or agency.
2. Audit without editing: list each detected pattern with its location and proposed fix, plus each empirical claim's evidence status.
3. Rewrite with the same structure, content, claims, and citations. Remove tells, match verbs to evidence, and keep legitimate hedging. Keep paragraph parity with the original.
4. Report the cleaned text and a short change log.

## Layer 1: General AI-tell catalog

Scan for and fix these patterns, subject to Layer 3 exceptions:
- Inflated significance ("marking a pivotal moment").
- Superficial "-ing" tails that fake depth ("..., highlighting...").
- Promotional or figurative language ("rich", "vibrant", "groundbreaking").
- Vague attributions ("experts argue" without a citation).
- AI vocabulary: delve, underscore, intricate, tapestry, testament, landscape (abstract), pivotal, showcase, foster, leverage (filler), realm, seamless.
- Copula avoidance ("serves as" to "is").
- Negative parallelisms ("not just X, but Y").
- Rule-of-three padding and synonym cycling for one referent.
- Filler ("it is worth noting that", "in order to").
- Overlong, clause-stacked sentences (see 2.11).
- Em dashes (remove all; recast with commas, colons, parentheses, or separate sentences).

Before: "Additionally, an enduring testament to the method's value is its ability to delve into intricate dependencies, showcasing a seamless integration that underscores its pivotal role."
After: "The method also captures higher-order dependencies, which the baselines miss (Table 2)."

## Layer 2: Academic AI tells

### 2.1 Over-claiming verbs
Empirical work shows and provides evidence; it does not prove universal truths. Watch: demonstrate, prove, establish, confirm, guarantee, and "significantly" without a test or number.
Before: "We prove that our method significantly outperforms all prior approaches."
After: "Our method improves held-out accuracy by 4--7 points over the strongest prior approach (Table 3); the gain is significant at p < 0.01 by a paired test."

### 2.2 Significance hype
Watch: paves the way for, a crucial/pivotal step toward, has the potential to revolutionize, opens new avenues, sheds light on, of paramount importance, bridges the gap.
Before: "This work paves the way for a new paradigm and sheds light on a problem of paramount importance."
After: "This work addresses error accumulation under long-horizon rollout (Section 4)."

### 2.3 Empty intensifiers
Watch: extensive, comprehensive, or thorough experiments; a wide range of; numerous; various.
Before: "We conduct extensive experiments on a wide range of datasets."
After: "We evaluate on three datasets (ImageNet, CIFAR-100, and iNaturalist)."

### 2.4 Novelty padding
Watch: "novel" more than once per section, "to the best of our knowledge", "for the first time".
Before: "We propose a novel framework and, to the best of our knowledge, are the first to study this."
After: "We study online calibration under delayed labels, which offline calibration work does not address."

### 2.5 Formulaic openers
Watch: "In recent years, X has attracted increasing attention", "With the rapid development of...", "Despite recent advances,...".
Before: "In recent years, tabular deep learning has attracted increasing attention."
After: "Most tabular deep learning models discard feature-type metadata and must relearn it from data."

### 2.6 Connective overuse
Do not start consecutive sentences with Moreover, Furthermore, Additionally, or In particular.
Before: "Moreover, the method is fast. Furthermore, it is simple. Additionally, it scales."
After: "The method is fast and simple, and it scales to one million rows (Section 5)."

### 2.7 Contribution-list cliches
Name a specific result in each contribution instead of restating the abstract.
Before: "Our contributions are: (1) a novel method; (2) extensive experiments; (3) strong results."
After: "We (1) introduce a metadata-aware encoder reaching 0.91 AUROC vs 0.86 for the strongest baseline; (2) show it stays within 2 points under 20% label noise where the baseline drops 9; (3) release the benchmark."

### 2.8 Citation dumping
Cite the one or two works that matter and explain why instead of dumping bracketed lists.
Before: "Many methods exist [3, 7, 9, 12, 15]."
After: "The closest prior method is TabNet [7], which encodes all features jointly; we instead condition on feature-type metadata."

### 2.9 Hedging-by-vagueness
Watch: somewhat, relatively, fairly, to some extent, quite. Quantify or cut.
Before: "Performance is somewhat better and relatively robust."
After: "Accuracy is 3 points higher and varies by less than 1 point across five seeds."

### 2.10 Boilerplate emphasis
Watch: "It is worth noting that", "It should be emphasized that", "Notably,", "Importantly,".
Before: "It is worth noting that, importantly, the gain holds across scenarios."
After: "The gain holds across all three scenarios (Table 4)."

### 2.11 Overlong, clause-stacked sentences
Watch sentences past about 30 words or with three or more subordinate clauses. Split them into one idea per sentence and cut empty clauses.
Before: "Existing methods, though promising, are largely empirical, with unclear principles underpinning their behavior, which limits their reliability and further progress."
After: "Existing methods stay empirical. Their principles are unclear, which limits reliability and progress."

## Layer 3: Preserve these

- Keep evidence-tied hedging ("suggests", "is consistent with", "we hypothesize that", "may indicate", "appears to") when uncertainty is real. Do not turn "suggests" into "proves".
- Keep passive voice when the actor is irrelevant ("Samples were normalized to total protein.").
- Keep first-person plural "we".
- Keep semicolons and occasional triples in moderation. Still remove all em dashes.
- Keep formal definitions, named methods and metrics, technical terms, equations, and symbols verbatim.
- Never invent, drop, or alter a number, equation, or citation key.

## Layer 4: Claim-evidence discipline

For every empirical claim, verify it has a number, figure, table, or citation, and match the verb to that evidence:
- Unbacked claim: add the evidence pointer or soften it (for example, state the accuracy drop and cite Figure 3).
- Verb stronger than evidence: downgrade it (for example, scope to "On these three datasets... (Table 2)").
- Vague magnitude: give a number or range (prefer ranges like "2--6%" over unstated averages) attributed to the method, metric, and strongest baseline, not a trivial baseline.

## Layer 5: Voice and venue matching

When prior papers by the author are supplied, match their sentence rhythm, connectives, hedging placement, section openings, notation, and recurring phrasings. Match the venue register (for example, terse and results-forward for ICLR or NeurIPS; more expository for Nature or PNAS). Without a sample, use clean, precise, venue-appropriate prose.

## Output

Return the cleaned text and a short change report covering patterns removed by type, claims softened or given evidence pointers, and voice or venue notes. Confirm that no number, equation, or citation was altered.
