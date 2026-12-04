# 08 · Building the deck (tool-side guidance)

How to turn the storyboard into real slides/charts. The book is tool-agnostic and was written for Excel/PowerPoint-era workflows (2015). The *rules* are timeless; the tool tips below are **[EXT]** and must be checked against the current environment.

## Contents
1. Which route to use for the deck
2. Chart production routes
3. Styling native PowerPoint charts the Storytelling-with-Data way
4. Chart-image route (`scripts/swd_charts.py`)
5. Progressive reveal (live) vs final annotated slide
6. Speaker notes, appendix, handouts
7. Slide master / theme choices
8. Post-build visual QA

---

## 1. Which route for the deck

- If this session offers a **dedicated slide-deck artifact type** or a slides skill, and the user did not ask for a `.pptx` file, build with that (follow its own instructions), but apply every content/design rule from this skill.
- If the user asked for PowerPoint / `.pptx`, or the environment has no better route: use the **pptx skill** (`/mnt/skills/public/pptx/SKILL.md`). Read it before writing any code.
- For a **circulated report**, the same storyboard can become a document: use the docs/Word/PDF routes the environment provides. Each page = one action-title + annotated chart + footnote.
- Always show the **storyboard table first** (slide #, action title, visual type, data, speaker note) and get a quick OK unless the user said "just do it".

## 2. Chart production routes (pick per chart)

| Route | When | Notes |
|---|---|---|
| **Native chart in the slide tool** (editable) | Bars, lines, stacked, simple scatter, area-free charts | Preferred by the pptx skill: the user can edit data. Style per §3 |
| **PNG from `swd_charts.py`** | Slopegraph, small multiples, annotated callouts, waterfalls with custom labels, heatmap tables, quadrant scatter, big-number art; or when exporting to a doc/HTML where native charts aren't possible | Use `slide_mode(True)` so the title and footnote stay native, editable text |
| **Table object** | Appendix tables, small lookup tables | Light borders / none |
| **Rebuilt in HTML/SVG** | Only if the deliverable is a web page | Same rules |

Never paste the book's page screenshots into the user's deliverable. They are personal reference images for Claude to *look at*, not content.

## 3. Native charts: SWD styling recipe  [EXT]

Defaults of every charting tool violate the book. Always override:

1. **Delete**: chart border, plot-area fill, gridlines (or `#E0E0E0` hairline), legend (use direct text labels or a title-embedded legend), data markers on lines (except focal points), 3D, shadows, gradients.
2. **Colors**: all context series `#BFBFBF`; axis text `#8C8C8C`; focal series accent (`#2E6FB7` default). One accent only.
3. **Highlight a single bar/point** when the tool can't color points: split into two series ("focus" and "context") that share the category axis and overlap 100% (or stacked with zero values), then give them different colors.
4. **Labels**: show data labels only on the focal series/points; hide the value axis if values are labeled; keep axis text 11-14 pt grey; ensure horizontal category text.
5. **Axes**: bars from zero; for lines, min/max may be tightened but say so; value-axis number format with units (`$#,##0`, `0%`).
6. **Titles**: the action title is a **slide text box**, not the chart title; turn off the tool's chart title.
7. **Annotation**: add text boxes + thin connector lines in the slide on top of the chart, color-matched to the focal series.
8. **Forecast**: separate series with dashed line style; add a translucent rectangle behind the forecast span.
9. **Sorting**: sort data **before** charting (largest at top for horizontal bars — in many tools the first category appears at the bottom, so reverse the order).

pptxgenjs option names that matter (verify in the pptx skill before use): `chartColors`, `showLegend:false`, `valGridLine:{style:'none'}` / `catGridLine:{style:'none'}`, `showValue`, `dataLabelPosition`, `dataLabelColor`, `valAxisHidden`, `valAxisMinVal`, `catAxisLabelColor`, `valAxisLabelColor`, `barGapWidthPct`, `lineSize`, `lineDataSymbol:'none'`, `barGrouping:'stacked'`. After writing the file, run the pptx skill's validator and render thumbnails to check visually.

## 4. Chart-image route

```python
import sys; sys.path.insert(0, "/mnt/skills/user/data-storytelling/scripts")   # adjust to where the skill is installed
import swd_charts as swd
swd.slide_mode(True)        # chart-only PNG (no title/footnote) to sit under a native title
fig = swd.line_focus(months, {"Received": rec, "Processed": proc}, focus="Processed",
                     subtitle="Number of tickets", mark_points={"Processed": [11]},
                     annotations=[(4, 181, "2 employees quit in May", 0.8, 70)], ylim=(0, 300))
swd.save(fig, "/home/claude/chart1.png")      # 200 dpi PNG, white background
```
Available functions: `line_focus`, `hbar_focus`, `vbar_focus`, `paired_bars`, `stacked100_hbar`, `slopegraph`, `waterfall`, `scatter_focus`, `big_number`, `heatmap_table`, `small_multiples`. Run `python scripts/render_examples.py` to see all of them; outputs are in `assets/examples/`. Standalone (non-slide) charts: leave `slide_mode(False)`; they include the action title, subtitle and source line.

Slide-mode PNGs are 12.1 x 5.0 in: on a 13.33 x 7.5 in slide place them at x = 0.6 in, y = 1.7 in, width = 12.1 in (title text box at y = 0.4 in, footnote at y = 6.9 in). Left-align with the title.

## 5. Progressive reveal vs final annotated slide

- **Live**: the same chart repeated across 3-6 slides, one more element emphasized each time (blank axes → first point → trend → turning point → implication). Keep chart position identical between slides so only the emphasis changes (it looks like animation when you flip). Or, in tools with animation, use only **Appear/Disappear** (no fly-in/fade/spin).
- **Circulated**: use the final state with all callouts. In a mixed deck, make the final annotated version the one that prints (put it on top / mark earlier steps hidden or in the appendix).
- State in speaker notes which beats are skippable if time is cut.

## 6. Speaker notes, appendix, handouts

- Notes: first line = the slide's "so what" (one sentence); then talking points; then the **transition sentence** to the next slide; then likely questions + answers.
- Appendix: divider slide "Appendix: supporting detail". Include data tables, methodology, definitions, extra cuts. Link from the main slides with a footnote ("Detail: A2").
- Handout/pre-read: add an executive summary slide first and a recap slide last; make titles carry the story; every data slide has a source and as-of date.

## 7. Master / theme

- Blank white background; one sans-serif family; title style 26-32 pt dark grey; no decorative bars, no gradients, minimal logo (small, one corner).
- Theme colors: grey ramp + one accent + (optional) one alert color. Name them so nobody reaches for the default Office palette.
- Left-align everything; use guides for margins (≈ 0.5 in on 13.33 in wide slides).
- If the brand template is mandatory: follow `01-context-audience-tone.md` §7 and the brand-color guidance in `03` §7 (one or two brand colors as accent, rest grey; or black/complementary if the brand color is weak).

## 8. Post-build visual QA

1. Render slides to images (the pptx skill documents how) and **look at each one**.
2. Run the four review tests from `06-qa-checklists.md` §5, especially the eyes test and horizontal-logic read-through of titles.
3. Check: text overflow, overlapping annotations, tiny fonts, clipped images, legend remnants, rotated labels, non-zero bar axes.
4. Fix, re-render, and only then deliver.
