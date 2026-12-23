---
name: msu-slide-skill
description: Beamer theme for full decks in the MSU PhD Research Notes format. Use only when KD asks for a presentation or deck file, and load figures-and-slides first. A single slide is a PNG from figures-and-slides, not this.
---

# MSU Slide Skill

Use this skill for full Beamer decks in the established MSU PhD Research Notes format. Load `figures-and-slides` first. Its rules on figures, text, story and checking apply here, and it covers single slides.

## Deliverable

Create a 16:9 Beamer PDF in the established PhD Research Notes style:

- white background, MSU green title bars, compact footer with deck title and slide count;
- equation-first technical explanations with symbols defined in prose;
- Technical takeaway, Source claim, and Caveat blocks where appropriate;
- source footers for paper claims and explicit labels for proposed weather adaptations;
- choose slide count and content density from the user's requested presentation length and detail level; do not assume every deck needs the same depth.

## Content priorities

For technical papers, explain the problem, definitions, method, equations, evidence, limitations, and implications. When the user asks for deeper treatment, expand the derivations and symbol definitions across multiple slides rather than shrinking text.

For stochastic ML or adversarial-robustness papers, give extra depth to:

1. the exact attack objective and perturbation geometry;
2. the gradient estimator derivation;
3. score-function versus reparameterization, including variance and differentiability assumptions;
4. what the attack changes in forecast space and downstream decisions;
5. how each object maps to ensemble weather forecasting.

Separate source claims from the presenter's interpretation, proposed extensions, or domain adaptations.

## Workflow

Reuse the local review-style.tex infrastructure when available. Build with the repository's Tectonic executable, render every page with Poppler, and inspect representative title, derivation, table, and conclusion pages before delivery. Keep the tex source beside the project sources and the final PDF under PhD Research Notes/output/pdf/.
