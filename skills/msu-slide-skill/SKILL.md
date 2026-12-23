---
name: msu-slide-skill
description: When the user asks for a full Beamer deck or presentation in the MSU or PhD Research Notes style. For one slide use figures-and-slides.
---

# MSU Beamer deck

Load `figures-and-slides` first. Its rules on figures, text, story and checking apply.

- 16:9 Beamer, white background, MSU green title bars, compact footer with deck title and slide count.
- Match slide count and depth to the talk length. For more depth, add slides instead of shrinking text.
- Paper talks cover problem, definitions, method, equations, evidence, limits and implications. Define symbols in prose.
- Use Technical takeaway, Source claim and Caveat blocks where they help, with a source footer for each paper claim. Keep source claims apart from the presenter's own view.
- For stochastic or adversarial ML papers, go deeper on the objective, perturbation geometry, gradient estimator and what changes downstream.
- Reuse the project's existing theme file. Build with `tectonic` and keep the `.tex` beside the PDF.
