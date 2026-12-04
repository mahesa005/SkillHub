# 05 · Patterns, model visuals, and case studies

Reusable "recipes" distilled from book chapters 6, 8, 9 plus the intro makeovers. Use these as design targets. **Page numbers = printed book pages.** Images are in `assets/book-pages/` (full-page personal-reference screenshots); original generated examples are in `assets/examples/`.

## Contents
1. Before → after makeovers (intro)
2. Five model visuals (Chapter 6) — design decisions dissected
3. Case study 1: dark background
4. Case study 2: progressive reveal (animation) for live + annotated for circulation
5. Case study 3: logic in order (one dataset, three stories)
6. Case study 4: spaghetti graph strategies
7. Case study 5: alternatives to pie charts
8. Recurring micro-patterns (cheat list)

---

## 1. Before → after makeovers  [BOOK intro p.3-6]  · `fig0-3`, `fig0-5`, `fig0-7`

| Example | Before ("showing data") | After ("storytelling with data") |
|---|---|---|
| **Ticket trend** | Default clustered bars, 24 bars, legend, gridlines, rotated month labels, no message | Two lines; "Processed" bolder than "Received"; labels directly at line ends; grey everything else; markers + numbers only on the last few points; **action title** "Please approve the hire of 2 FTEs…"; annotation explaining May departures; source footnote |
| **Science program survey** | Two pie charts (pre/post) | Before/After bars on a shared baseline; color emphasizes the positive categories; callout text beside the data; title "Pilot program was a success"; note on n=100 and 100% response |
| **Retail price** | Clustered bar by product by year (rainbow legend) | One line chart, grey lines, **accent only on the key stretch**, shaded "Recommended range", title states the recommendation |

Pattern in all three: **title = conclusion/ask, one accent color, direct labels, annotation, source line**.

## 2. Five model visuals (Chapter 6)  [BOOK p.151-163]

### 2.1 Line graph with context lines  [p.152-154]  · `fig6-1_model-line-graph`
Annual giving campaign progress.
- Everything titled and labeled: chart title, y-axis title, x-axis title; lines **directly labeled**.
- Focus on "Progress to date": **blue, thick, final-point marker and label, larger text**.
- Context included but pushed back: **goal line** in thin grey; **last year** as thinner, lighter blue (ties visually without competing).
- Chart title in **dark grey** (not black) so black can remain a standout color when needed.
- Axis choices are deliberate: y-axis keeps zeros (thousands feel less intuitive); x-axis labeled every 5th day (trend matters, not each day). *No single right answer; decide on purpose.*

### 2.2 Annotated line with forecast  [p.154-156]  · `fig6-2_model-annotated-forecast`
- **Actual = solid line; forecast = thinner dotted line** (dots imply less certainty) + ACTUAL / FORECAST labels in caps under the axis + very light background shading on the forecast span.
- Everything grey except: title, **dates in text boxes (blue)**, data line, markers only at annotated points (white fill + blue outline for history, smaller solid for forecast), numeric labels from the last actual forward.
- Last actual value label is **bold** (anchor for the forecast); history is not labeled; y-axis kept for magnitude.
- Footnote small and low-priority explains forecast assumptions.
- Eye path: title (top-left, larger dark grey) → blue dates → line.

### 2.3 100% stacked bars over time  [p.156-158]  · `fig6-3_model-100pct-stacked`
Projects Miss/Meet/Exceed goals by quarter.
- Title, legend, y-axis title and footnote aligned on one left edge; right-justified callout aligned with the last bar and legend.
- **Single attention color: burnt red** on the "Miss" series with white numeric labels on key points; the other series in two greys.
- Order Miss → Meet → Exceed with **Miss at the baseline**, so change over time in the problem series is easy; "Exceed" is easy at the top; "Meet" in the middle is harder — acceptable because lower priority.
- Years used as **super-categories** on the x-axis (less repetition); footnote adds total project counts (lost in 100% form).
- Action text: "As of Q3 2015, more than 1/3 of projects are missing goals".

### 2.4 Positive/negative stacked bars (gap analysis)  [p.158-160]  · `fig6-4_model-pos-neg-stacked`
Expected director population: today's directors, promotions, acquisitions, attrition (negative), unmet need (gap).
- Direction encodes meaning: **attrition goes below the axis**; additions go above; the **gap is outline-only** (visually "empty space").
- Color tie-ins: today's directors medium blue; attrition lighter version of the same blue; additions green (positive); gap bold black outline + big bold black numbers.
- Series order is deliberate: base = today's; additions above; gap at the top where the eye lands.
- Text labels at right are colored to match their series; only the gap is numerically labeled; axis preserved but grey.
- Text sizes same except where emphasis is intended.

### 2.5 Horizontal stacked bars (survey priorities)  [p.161-162]  · `fig6-5_model-horizontal-stacked`
Top 15 development priorities: most important / 2nd / 3rd.
- Stacked because the data are naturally "1st + 2nd + 3rd choices", shown as darkest → lightest of one hue.
- Categories sorted by total descending; **top 3 emphasized** with color that also colors their category name and total %.
- In-bar numeric labels kept but de-emphasized (small, light, left-aligned for a clean scan line); x-axis removed since values are labeled.
- Headers ("PRIORITY", "TOTAL %") in caps for scanning; key words in the legend bolded; details in footnote (N=4,392; question wording).

## 3. Case study 1 — Dark background  [BOOK p.208-210]  · `fig9-1_dark-vs-white-background`, `fig9-3_dark-background-remake`
- Default recommendation: **white**. Blue/black backgrounds feel heavy and steal attention from data.
- When brand requires dark: reverse your logic. On black, **grey recedes and white/bright pops**; colors normally avoided on white (e.g., yellow) become eye-catching. Same data and layout read with a completely different tone — a demonstration that color sets tone.
- Practical [EXT]: increase text size/weight slightly, avoid thin grey text, test projection.

## 4. Case study 2 — Progressive reveal (live) + annotated view (circulated)  [BOOK p.210-218]  · `fig9-11_annotated-circulated-version`
Problem: one dense chart on screen → viewers jump to the spike, stop listening, you lose control.
Solution:
1. **Blank chart first**: axes + titles only; explain what's on each axis and the definition ("active user = unique users in past 30 days").
2. **Reveal in beats**, each beat shows only the part you're talking about (launch point → early growth → steep promo-driven phase → flat quality phase → viral phase → forecast "we'll pass 100K in June").
3. For the circulated version: **single annotated line** with callouts along the timeline, each tied to a period.
4. Technical implementation: stack the images on one slide and use simple **Appear/Disappear** (no fly-ins or fades — "the 3D of animation"), final annotated version on top so printing shows it. Or use consecutive slides and circulate only the last.
5. Know your story well enough to narrate without the visual.

## 5. Case study 3 — Logic in order (one dataset, three stories)  [BOOK p.219-226]  · `fig9-13-14_order-and-story-highlights`, `fig9-17-19_same-order-different-stories`, `fig9-20_comprehensive-visual`
Dataset: satisfaction by feature (not used → completely satisfied), 15 features.
- Original had an unstated "so what" and the eye went to a black "Have not used" block.
- **Three possible stories**: (1) where users are most satisfied, (2) least satisfied, (3) which features go unused.
- To tell **one** story: reorder so the relevant segment starts at the baseline and sort bars by it; color that segment; action title.
- To tell **all three**: **keep one fixed order** and highlight each story by color + callout box in turn. Don't make viewers relearn a reshuffled chart (that's a mental tax). First present the base chart, explain the scale (positive at right, negative at left), then reveal the highlights one at a time.
- Circulated version: compress all highlights into one comprehensive visual with three colored callouts. Dense for live; fine for a document.
- Always: ordinal categories (e.g., age bands) keep their natural order; use color/position/callouts to direct attention instead.
- Note the footnote prompt: put the survey context (n, representativeness, date) on the chart.

## 6. Case study 4 — Spaghetti graph  [BOOK p.227-234]  · `fig9-21-22_spaghetti-and-emphasis`, `fig9-24`, `fig9-25`, `fig9-27`
Five-line chart of nonprofit types funders support.
1. **Emphasize one line at a time** (color, thickness, end marker + label; others grey) → great for live, cycling lines with voiceover.
2. **Separate spatially**: vertical small multiples sharing the x-axis (trend per category); or horizontal small multiples sharing the y-axis (compare levels across categories). Keep **identical axis ranges**. Axes may be omitted if start/end values are labeled.
3. **Combined**: small multiples + one colored line per panel with the others faint in the background → best for circulated reports.
4. Ask if you can show **less data** (fewer categories or years).

## 7. Case study 5 — Alternatives to pie charts  [BOOK p.234-240]  · `fig9-29-30_pie-alt-numbers-and-bars`, `fig9-31_pie-alt-100pct-stacked`, `fig9-32_pie-alt-slopegraph`
Same before/after science survey; four replacements:
1. **Show the numbers** ("70% of kids expressed interest after the program, compared to 44% before" — if that's the only message, that's all you need).
2. **Simple bar**: Before and After adjacent on a common baseline; limited to two colors (grey/blue); callouts near the data.
3. **100% stacked horizontal**: keeps part-to-whole; consistent baselines left and right so negative and positive ends can both be compared; keep x-axis labels so values can be read from either end.
4. **Slopegraph**: shows change by slope and rank by position; loses fixed category order and part-to-whole.
Choose by what you want the audience to do with the data.

## 8. Recurring micro-patterns (cheat list)

- **Push everything back first, then pull forward** what the story needs.
- **Accent color + same-color text**: the callout text color equals the data it describes; the title may also echo it.
- **Marker on the "look here" point** + a number label only there.
- **Context lines** (goal, average, last year) = thin + grey/light.
- **Shaded band** for a range, target or forecast span.
- **Super-categories** to group many labels.
- **Action title in top-left**, footnote bottom-left with source/as-of.
- **Same chart repeated with different emphasis** = story beats.
- **Never make the audience search a legend.**
- **Make the audience's next step obvious**: the ask is a sentence on the slide.
