# 02 · Choosing the visual (by goal, audience, and mechanism)

The book's own answer to "what's the right graph?" [BOOK p.69]: **whatever is easiest for your audience to read.** Often several charts would work; what matters is that the need ("what must the audience know/do?") is clearly articulated first. Then test by showing a draft to someone and asking them to think aloud: where do they look, what do they see, what do they ask?

Legend: **[BOOK]** from *Storytelling with Data*; **[EXT]** my extension. Image refs point to files in `assets/book-pages/` (book screenshots, personal reference) and `assets/examples/` (original generated examples).

## Contents
1. Fast decision procedure
2. Goal → chart lookup table
3. Audience & mechanism modifiers
4. Per-chart reference sheets (do / don't / design rules)
5. Charts to avoid (and what to use instead)
6. Universal rules (baseline, axes, labels, order, time)
7. Handling "too many series" (spaghetti), "too many categories", "numbers of very different size"
8. Chart-choice self-test

---

## 1. Fast decision procedure

1. **How many numbers must the audience take away?** One or two → **simple text** (big number + few words). Don't wrap a graph around two numbers [BOOK p.38-40].
2. **Will people look up specific values, or compare mixed units?** → **table** (or **heatmap** table if patterns matter) [p.40-42]. Avoid tables in live presentations.
3. **What relationship is the message about?** Use the lookup table in §2.
4. **Who is looking, and how?** Apply §3 (technical level, live vs circulated).
5. **Draft, then declutter, then focus** (`03-declutter-focus-design.md`). A right chart with default clutter still fails.
6. **Run the self-test** in §8.

## 2. Goal → chart lookup

| Goal / message | First choice | Alternatives | Notes |
|---|---|---|---|
| Emphasize one or two numbers | **Simple text** | Big-number callout slide | Make the number the biggest thing on the slide; a few supporting words |
| Look up exact values; mixed units; mixed audience | **Table** (light borders) | Heatmap | Right-align numbers; keep design quiet [p.40-41] |
| Spot high/low in a table | **Heatmap** (single-hue saturation) | Table + bold on key cells | Always include a LOW–HIGH legend [p.42-43] |
| Trend over time (continuous) | **Line** | Vertical bar for few discrete periods; slopegraph for 2 points | Consistent time intervals; direct-label lines [p.45-47] |
| Change between exactly two periods across many categories | **Slopegraph** | Dumbbell/paired horizontal bars [EXT] | Fails if lines overlap too much [p.47-49] |
| Compare categories (rank) | **Horizontal bar** | Vertical bar if few short labels | Sort by value unless natural order exists; zero baseline [p.50-58] |
| Compare a category before vs after | **Simple bar (two bars/category)** or **slopegraph** | 100% stacked horizontal | Put compared things adjacent, on a common baseline [p.236-239] |
| Parts of a whole at one point in time | **100% stacked horizontal bar** (or labeled single stacked bar) | Bar chart with a "Total 100%" row | Avoid pie/donut [p.61-65] |
| Parts of a whole over time | **100% stacked vertical bars**; put the key series at the baseline | Line per part if few parts | Add absolute totals in a footnote [p.55, p.156-158] |
| Survey on a Likert (negative → positive) scale | **100% stacked horizontal bar**, negatives left, positives right | Diverging bar [EXT] | Consistent baselines at both ends make end segments easy to compare [p.58-59] |
| How a total changes (start → adds → subtracts → end) | **Waterfall** | Stacked bar with invisible base ("brute-force") | [p.55-57] |
| Relationship between two numeric variables | **Scatterplot** | Quadrant-labeled scatter | Annotate; technical audiences only unless well explained [p.44-45, p.136-138] |
| Numbers of vastly different magnitudes | **Square area** | Annotated big numbers | The one exception where area works [p.59-60] |
| Forecast vs actual | **Line, solid actual + dotted forecast + light shading** | | Never plot both as one undifferentiated line [p.154-156] |
| Min/avg/max band or uncertainty | **Line with range lines/band** | | [p.46-47] |
| Many time series, need to see each | **Small multiples** (same axes) or **one highlighted line + grey rest** | Sparklines | See §7 [p.227-234] |
| Gain/loss around a baseline over time | **Stacked bars with positive/negative series** | Waterfall | [p.158-160] |
| Process/flow, org chart, map | Diagram/map [EXT] | | Out of the book's scope; apply the same declutter/focus rules |
| Distribution (spread of values) | Histogram / box plot [EXT] | Dot plot | Not covered by the book; label clearly and explain how to read for non-technical audiences |

## 3. Audience & mechanism modifiers

| Situation | Adjustment |
|---|---|
| **Non-technical / executive audience** | Prefer simple text, line, horizontal bar. Avoid scatter, dual encodings. Put the conclusion in the title. Unfamiliar chart (slopegraph, waterfall) → spend one sentence teaching how to read it. |
| **Technical / skeptical audience** | Scatter, ranges, small multiples are fine. State n, data source, method; never distort axes; consider a clinical palette. |
| **Live presentation** | Fewer series; progressive reveal of one chart in 3-6 beats; no tables; big text. |
| **Circulated document** | Annotate the final view directly on the chart; include source and as-of date; consider small multiples or a combined view. |
| **Same chart repeated across the deck** | Keep chart type and color meaning consistent so you "train" the audience once [p.120]. Don't vary type for novelty. |
| **Audience resistant to a new chart style** | Show side-by-side before/after, explain the benefit, offer options, recruit a vocal ally [p.149-150]. |
| **Mobile / small screen** | [EXT] Fewer categories, bigger text, horizontal bars over vertical with long labels. |

## 4. Per-chart reference sheets

### 4.1 Simple text  [BOOK p.38-40]  · image: `fig2-3_simple-text`, `fig2-1a_visuals-I-use-most`
- **Use when**: one or two numbers carry the message.
- **How**: the number set very large; 5-10 words of context; one accent color. Example pattern: "**20%** of children had a traditional stay-at-home mom in 2012, compared to 41% in 1970".
- **Caution**: if you convert two numbers into a single derived number (e.g., "% decrease"), consider what context disappears. Keep the raw anchors when the magnitude matters.
- **Don't**: put 1-2 numbers in a bar chart with outside labels (it also distorts perception of relative height).

### 4.2 Table  [BOOK p.40-41]  · image: `fig2-4_table-borders`
- **Use when**: mixed audience will each look for their row; multiple units; precise lookup.
- **Design**: let data lead. Light grey borders or no borders (use whitespace). Heavy borders and banded shading compete with the numbers. Left-align text, right-align numbers.
- **Don't**: show a table in a live talk unless it's the point. Put the full table in the appendix and highlight 1-3 cells on the main slide.

### 4.3 Heatmap  [BOOK p.42-43]  · image: `fig2-5_heatmap`, `fig4-15_rainbow-vs-single-color`
- **Use when**: a table where the eye needs help finding highs/lows.
- **Design**: one hue, varying saturation (higher = more). Include a LOW–HIGH key. Avoid a rainbow: every cell different color means nothing stands out [p.118-119].

### 4.4 Scatterplot  [BOOK p.44-45, 136-138]  · image: `fig2-6_scatterplot`, `fig2-7_scatter-modified`, `fig5-6_visual-hierarchy-scatter`
- **Use when**: relationship between two numeric variables (e.g., miles driven vs cost per mile).
- **Design**: grey points for context; accent color for the points that matter; draw a labeled average/benchmark line; label quadrants with short phrases (e.g., "High satisfaction, many issues"); label only quadrants that contain data.
- **Audience**: more common in science; non-technical audiences may find it hard → add a one-line "how to read".

### 4.5 Line graph  [BOOK p.46-47]  · image: `fig2-8_line-graphs`, `fig2-9_line-range-avg-min-max`, `fig6-1_model-line-graph`
- **Use when**: continuous data, especially time.
- **Rules**: consistent intervals on the x-axis (don't mix decades and years); direct-label each line instead of a legend; a nonzero baseline is allowed on lines (we judge position, not length) but flag it and don't overzoom noise.
- **Emphasis pattern**: de-emphasized grey/thin lines for context (targets, last year), thick accent line for the subject, marker + label on the final point.
- **Variants**: single series; two series; multiple series (limit); min/avg/max range; forecast (dotted + shading).

### 4.6 Slopegraph  [BOOK p.47-49]  · image: `fig2-10_slopegraph`, `fig2-11_slopegraph-highlight`, `fig9-32_pie-alt-slopegraph`
- **Use when**: two time points / two conditions across many categories; you want rate-of-change at a glance without explaining "rate of change".
- **Design**: label category at left with starting value, ending value at right; highlight the single line that carries the story, rest grey.
- **Avoid when**: many lines overlap, or categories must stay in a fixed (ordinal) order, since position is set by value.

### 4.7 Vertical bar (column)  [BOOK p.50-54]  · image: `fig2-13_bar-zero-baseline`, `fig2-15-16_bars-and-stacked-compare`
- **Use when**: few categories with short labels; discrete periods.
- **Rules**: **ALWAYS start at zero** — eyes compare bar endpoints, so truncation produces a false comparison (the book's example turned a 13% visual change into a 460% one). Bars wider than the gaps, but not so wide viewers start comparing areas.
- **Multi-series**: gets harder as series increase; the grouping that arises from spacing makes category order matter. Structure the hierarchy so the key comparison is adjacent.

### 4.8 Horizontal bar  [BOOK p.57-58]  · image: `fig2-18_horizontal-bars`, `fig2-23_pie-replacement-bar`
- **The book's go-to for categorical data.** Long labels read naturally left-to-right; eyes hit the label before the value.
- **Order logically**: natural order if one exists (age ranges, Likert scale); otherwise sort by value with the most important at top [p.58, case study 3].
- **Label**: either direct data labels (omit axis to avoid redundancy) or keep a de-emphasized grey axis if only the big picture matters [p.52].

### 4.9 Stacked bars (vertical, horizontal, 100%)  [BOOK p.54-55, 58-59, 156-162]  · image: `fig2-19_likert-100pct-stacked`, `fig6-3_model-100pct-stacked`, `fig6-4_model-pos-neg-stacked`, `fig6-5_model-horizontal-stacked`
- **Use when**: total AND composition matter.
- **Limitation**: only the series touching the baseline is easy to compare across categories. Put the series that matters most at the baseline (or at the top, if a consistent top edge exists).
- **100% version**: tells composition; add absolute totals in a footnote.
- **Likert/survey**: 100% stacked **horizontal** with negative on the left, positive on the right gives two consistent baselines (left and right) [p.58-59, 237].
- **Color**: single-hue ramp for ordered categories; a different hue for "neutral/not used".

### 4.10 Waterfall  [BOOK p.55-57]  · image: `fig2-17_waterfall`
- **Use when**: explaining how a start value becomes an end value via additions and subtractions (headcount, revenue bridge, budget variance).
- **Design**: start and end bars in one color, additions in a second, deductions in a third (or grey + accent); label each step; action title states the net result ("…headcount increased 16% over the year").
- **Build**: native waterfall if the tool has it; else stacked bars with the first series invisible.

### 4.11 Square area  [BOOK p.59-60]  · image: `fig2-20_square-area`
- **Use only** when magnitudes differ enormously (e.g., 100 → 25 → 9 funnel). The second dimension makes the small value still visible in a compact space. Annotate with the actual numbers.

### 4.12 Small multiples / sparklines  [BOOK p.231-234]  · image: `fig9-24_spaghetti-pull-apart-vertical`, `fig9-25_spaghetti-pull-apart-horizontal`, `fig9-27_small-multiples-combined`
- **Use when**: many series would form spaghetti.
- **Rule**: **identical axes** (same min/max) across the small charts so comparison stays honest.
- **Choose direction**: stack vertically with a shared x-axis (trend within each category matters most); line up horizontally with a shared y-axis (comparison of levels across categories matters most).

### 4.13 Annotated line / "story chart"  [BOOK p.154-156, 217-218]  · image: `fig6-2_model-annotated-forecast`, `fig9-11_annotated-circulated-version`
- A line with a handful of text boxes tied to specific markers. This is the **circulated** counterpart of the progressively revealed live chart.

---

## 5. Charts to avoid (and what to use instead)  [BOOK p.61-68]

| Avoid | Why (book) | Use instead |
|---|---|---|
| **Pie** | Eyes can't judge angles/areas well; similar slices are indistinguishable; 3D tilts values (the book's example: the visually largest slice wasn't the largest) | Horizontal bar sorted by value (+ "Total 100%" row if "whole" matters); simple text; 100% stacked bar. `fig2-21-22_pie-problem`, `fig2-23_pie-replacement-bar`, `fig9-29-30…`, `fig9-31…`, `fig9-32…` |
| **Donut** | Asks viewers to compare arc lengths: harder still | Same alternatives as pie |
| **3D (any chart)** | Distorts perceived values; adds floors/side panels; Excel's 3D bar heights are read off an invisible plane. Only acceptable if you truly plot a third dimension (and even then, take great care) | Flat 2D version |
| **Secondary y-axis** | Hard to tell which series reads against which axis; implies a relationship | (1) drop the axis and label the series' points directly; (2) split into two stacked charts that share the x-axis, each with its own left axis [p.67-68]. `fig2-26…`, `fig2-27…` |
| **Area charts** (most) | 2-D area is hard to quantify | Line or bar; exception: square area for huge magnitude differences |
| **Spaghetti graph** | Overlapping lines you can't follow | Highlight one line at a time; small multiples; combined [p.227-234] |
| **Rainbow color per category** | Everything differs, so nothing stands out | One accent + grey, or single-hue saturation |
| **"Infographic" fluff** | Garish oversize numbers, clip-art: shallow to discerning audiences [p.60-61 box] | Informative graphics; a story first. Good infographics (data journalism) answer who/what first |
| **Truncated bars** | False comparison; ethical + credibility risk [p.52-53] | Zero baseline |
| **Dark/colored backgrounds** | Heavy; pulls eye to background | White (unless brand-forced) |

## 6. Universal rules

- **Zero baseline for bars. Always.** For lines it's acceptable to start higher (state it, avoid exaggeration).
- **Titles**: every chart needs a title and every axis needs a title (rare exceptions; e.g., when the axis would trigger a debate that distracts from the relative shape and you made that call deliberately, as in the McCandless break-up graph [p.142-143]).
- **Units on numbers**: keep `$`, `%`, thousands separators on labels (don't rely on the title to say "dollars").
- **Axis labels**: drop trailing zeros (`$10` not `$10.00`), abbreviate months (Jan, Feb…) to keep text horizontal; avoid diagonal text (rotated text read ~52% slower at 45°, 205% slower at 90° in the study the book cites).
- **Order**: logic first (natural/ordinal order → else sorted by value). Don't reshuffle categories between slides of the same data; you force relearning [p.222].
- **Positive on the right/up, negative on the left/down.** Don't flip common conventions [p.125].
- **Consistent time intervals** on a time axis.
- **Direct labels** over legends (Gestalt proximity; viewers' short-term memory holds only ~4 chunks) [p.96, 101].
- **Same chart type for the same information** across the deck; don't vary for novelty [p.120].
- **Never manipulate the visual to fit the message.** One discerning viewer can discredit the whole story [p.53 box].

## 7. Special situations

**Too many series (spaghetti).** Options, in order of how often they work [p.227-234]:
1. Reduce data: do you need all categories/all years?
2. Emphasize one line at a time (accent + thick + end label; others grey).
3. Separate spatially (small multiples with identical axes).
4. Combine 2 + 3: small multiples with the focal line in color and the others as faint grey context.
Live → 2 (one line per beat). Circulated → 4 or 3.

**Too many categories.** Show the top N plus "Other" (state N), group into super-categories to create hierarchy [p.136 box], or put the full table in the appendix.

**Numbers of vastly different magnitude.** Square area; or split into two charts with an explicit scale note; avoid dual axes.

**Part-to-whole, but pie feels natural.** Replace with a labeled horizontal bar sorted descending plus a "Total 100%" line; if only one part matters, use simple text: "34% of the market".

**Before/after comparison.** Prefer two adjacent bars per category on a shared baseline (simplest), a 100% stacked bar (if part-to-whole matters), or a slopegraph (if rank and slope matter). The book's science-program example shows four pie replacements side-by-side: `fig9-29-30…` to `fig9-32…`.

## 8. Chart-choice self-test

- Can the audience state the "so what" within ~5 seconds? (The book notes people give you roughly 3-8 seconds before deciding whether to keep looking [p.108].)
- If the chart were removed, could the title alone carry the message? (If yes, the chart is evidence; good.)
- Is the comparison that matters done along a **common baseline** or **adjacent**?
- Is anything encoded by color that a viewer might read as quantity? (Color is categorical; length, position, and to a lesser extent size/saturation are quantitative [p.105].)
- Would a friend, thinking aloud, notice what you want them to notice first?
