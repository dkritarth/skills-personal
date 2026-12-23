---
name: figures-and-slides
version: 1.0.0
description: KD's rules for every plot, map, chart, table image, diagram, slide and deck. Load before making or changing any visual, and before delegating one. Covers format, layout, colour, captions, slide style, deck story and the render check.
---

# Figures and slides

This is the only copy of these rules. KD has repeated most of them across many threads. Project files may add data paths or a house builder, but they do not override this file. KD's current message does.

Set `SKILL_DIR` to the folder that holds this file.

## Which format

| KD asks for | Give |
|---|---|
| A figure, plot, map or result | PNG, white background, readable once pasted into Google Slides |
| "A slide" | One 16:9 PNG, 3840 x 2160. No Beamer header, footer or page number |
| "A table" | A PNG of the table only, no heading or prose around it, plus the numbers as text in chat |
| An equation or loss for a slide | PNG with the equation on top and every symbol defined below it |
| A deck, presentation or meeting slides as a file | Beamer PDF, reusing the last deck's theme, plus one PNG per figure |
| An addition to an existing Beamer deck | Native frames and TikZ that match the neighbouring frames, not pasted images |
| An interactive demo | HTML |

`html_render` may help explain something in chat. It never replaces the PNG.

## Before drawing

1. If KD points to an earlier figure or deck, open it and match its layout, panels, colours and scales. If KD says "like before", find it before drawing anything.
2. Reuse the project's plotting module or builder. Extend it rather than writing a one-off script.
3. An outside screenshot is inspiration. Do not copy it exactly.

## Every figure

- **Standalone.** Title, variable, units, region, date and valid time, model, lead and legend are readable on the image itself. Print the key values on it.
- **Units.** Every map has a colourbar with units. One unit per quantity: K for temperature, m/s for wind.
- **Same scale.** Panels, models, dates and sibling reports that will be compared share one colour scheme and one range. Zero change is white.
- **Slide-sized.** Split tall or crowded figures into one PNG per region or model. Combine only when the same case is compared on one axis.
- **Tight.** Little white space around or between panels. In matplotlib: `savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.05, facecolor="white")`.
- **Plain labels.** Use names a newcomer understands. No internal codes, run IDs, variant numbers or step counts when an epoch or a name would do.
- **No residue.** Leave out "not verified", budget tags, status stamps, tool names, people's names and "someone asked for this".
- **Consistent type.** One font family. No clipped or overlapping text.

## Weather results

- Show fields as maps, not only numbers or bars. Give a global view and a regional zoom with coastlines, borders and the target outline in dark lines.
- For an attack, show clean, perturbed and difference side by side. Cover the input at t0 and t0-6h, and the forecast at the target lead. Add intermediate leads when the question is how it evolves.
- For wind, overlay clean arrows in black and perturbed arrows in orange. Do not plot a difference of directions.
- For distributions, overlay clean and perturbed KDEs on one axis with the members as ticks or dots below. Add the target or fitted curve when it matters.
- Plot raw values. Use a log axis when values span orders of magnitude.

## Slides

Copy [assets/slide.tex](assets/slide.tex) for method, loss, architecture and concept slides, then build with `tectonic`. It carries the approved look: 16:9 white canvas, large dark green title, sans-serif math, rounded boxes, dark arrows, blue for frozen parts, red for trained parts, grey for data.

- One idea per slide. The figure leads, with one or two short lines of explanation. Put the diagram and its text on the same slide.
- For an equation: a one-line intro, the equation, then one card per term saying what it is and what it asks for.
- Write for a mixed audience that includes people outside machine learning. Use a picture before a formula. Keep optimiser-step plots for backup slides.
- Title slides carry KD's name only, unless they say otherwise.

## Decks

Tell a story in this order: recap or problem, how the method works, experiments, findings, conclusion, next steps. End each topic with what was concluded. Leave out failed attempts unless KD wants them. Do not state whose idea something was.

## Check before sending

1. Open every rendered PNG or PDF page and look at the whole image. A script that ran without errors is not a check.
2. Look for clipped or overlapping text, blank areas, missing units, mismatched scales, a wrong date, and a missing panel.
3. Check that the numbers are plausible and agree with the source file.
4. Shrink it to about 1000 px wide. If you cannot read it, neither can the room.

## Hand over in chat

- Embed each image, then explain it in plain words: what is plotted, what each symbol or colour means, and what to take from it.
- With more than one file, add a table: number, clickable file link, one-line caption.
- Say which ones belong on slides.
- When new results arrive for a figure KD already uses, redraw the same set without being asked.
