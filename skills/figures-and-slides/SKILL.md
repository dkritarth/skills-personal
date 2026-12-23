---
name: figures-and-slides
version: 1.1.0
description: When the user asks for a slide, deck, figure, plot, chart, map, table image, diagram or equation image, or asks to change one. Also when a report you are writing needs figures.
---

# Figures and slides

The user's message overrides this file. This file overrides project notes on format and style.

## Format

| Asked for | Deliver |
|---|---|
| Figure, plot, map, result | PNG, white background, readable when pasted into a slide |
| A slide | One 16:9 PNG, 3840 x 2160, no header, footer or page number |
| A table | PNG of the table only, plus the numbers as text in chat |
| An equation | PNG, equation on top, every symbol defined below |
| A deck or presentation file | Beamer PDF in the last deck's theme, plus one PNG per figure |
| A change to a Beamer deck | Native frames and TikZ matching nearby frames, not pasted images |
| An interactive demo | HTML |

An inline HTML render may help explain. It never replaces the PNG.

## Before drawing

- If the user points to an earlier figure, or says "like before", open it and match its layout, panels, colours and scales. Outside screenshots are inspiration only.
- Extend the project's plotting module instead of writing a one-off script.
- For weather or climate fields, read [references/weather.md](references/weather.md).

## Every figure

- Readable alone: title, variable, units, place, date and time, model, legend and key values are on the image.
- Compared panels and reports share one colour scheme and range. Zero change is white. One unit per quantity.
- One PNG per region or model when tall or crowded. Combine only to compare the same case on one axis.
- Little white space: `savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.05, facecolor="white")`.
- Plain names. No internal codes, run IDs, status stamps, "not verified" notes, tool names or credit for ideas.
- One font family. Nothing clipped or overlapping.
- Raw values, with a log axis when they span orders of magnitude.

## Slides

Start from [assets/slide.tex](assets/slide.tex) for method, loss, architecture and concept slides. Blue is frozen, red is trained, grey is data.

- One idea per slide. The figure leads, with one or two short lines on the same slide.
- For an equation, add one card per term: what it is and what it asks for.
- Write for people outside the field. Picture before formula. Optimiser detail goes in backup.
- Deck order: recap or problem, method, experiments, findings, conclusion, next steps. End each topic with its conclusion. Leave out failed attempts. The title slide names only the presenter.

## Check

Open every rendered image or page and look at it at about 1000 px wide. Fix clipping, overlap, blank areas, missing units, mismatched scales, wrong dates and unreadable text. Check that the numbers are plausible and match the source.

## Hand over

Embed each image in chat. Explain what is plotted, what each symbol and colour means, and the takeaway. For several files, add a table of number, clickable link and one-line caption, and say which belong on slides. Redraw the same set when new results arrive.
