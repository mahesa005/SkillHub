# 03 · Declutter, focus attention, think like a designer

Covers book chapters 3, 4, 5. Page numbers = printed book pages. **[BOOK]** = from the book; **[EXT]** = my practical extension.

## Contents
1. Cognitive load and the signal-to-noise idea
2. Gestalt principles → what to remove/how to group
3. The 6-step declutter recipe (with the ticket example)
4. Alignment, whitespace, diagonals, contrast
5. How people see: memory and preattentive attributes
6. Using size, color, position
7. Color rules (sparingly, consistently, color-blind, tone, brand, dark backgrounds)
8. Designer's lens: affordances, accessibility, aesthetics, acceptance
9. Words: titles, axis titles, annotation, action titles
10. Typography & text sizing [EXT]
11. Slide anatomy blueprint [EXT]

---

## 1. Cognitive load  [BOOK ch.3 p.71-73]
- Every element on a page costs the viewer mental effort (cognitive load). Extraneous load = effort that doesn't help understanding.
- Tufte's **data-ink ratio** / Duarte's **signal-to-noise ratio**: maximize the share of the graphic devoted to data/message.
- What matters most is **perceived** cognitive load: viewers decide in an instant whether something looks hard. Clutter makes simple things look complicated, and viewers disengage ("ugh").
- Rule: **if removing it changes nothing, remove it.** If you can't remove it, push it to the background (light grey) [p.133].

## 2. Gestalt principles  [BOOK p.74-80]  · image: none (conceptual); applied in `fig3-24_declutter-before-after`

| Principle | People tend to… | Apply it to… |
|---|---|---|
| **Proximity** | group things that are close | Put labels next to the data they describe (direct labeling); use spacing to create rows vs columns in tables |
| **Similarity** | group things of similar color/shape/size/orientation | Same color for a label and its series; same grey for all "context" elements |
| **Enclosure** | group things inside a boundary (even light shading) | Shade a forecast region; box a callout; **don't** box the whole chart |
| **Closure** | mentally complete missing outlines | Remove chart borders, backgrounds; the chart still looks whole |
| **Continuity** | follow smooth lines and fill gaps | Remove the y-axis line; the aligned labels/bars imply it |
| **Connection** | treat connected things as a group (stronger than color/shape) | Lines connect points in line charts and slopegraphs |

## 3. The 6-step declutter recipe  [BOOK p.90-98]  · image: `fig3-24_declutter-before-after`, `fig4-10-14_ticket-focus-steps`

Starting point: a default Excel-style line chart of tickets received vs processed with border, gridlines, markers, rotated labels, legend, and rainbow-ish colors.

1. **Remove chart border.** (Closure: it still looks cohesive; use whitespace to separate from other elements.)
2. **Remove gridlines** (or make them thin and light grey). More contrast for data.
3. **Remove data markers** (the line already shows the data; keep markers only on purpose, e.g., to flag one point).
4. **Clean up axis labels.** Drop trailing zeros (`$10`, not `$10.00`); abbreviate months so text is horizontal; keep `$`, `%`, commas on numbers.
5. **Label data directly** instead of a legend (proximity). Less back-and-forth.
6. **Use consistent color** so label color matches data color (similarity).

Then (chapter 4/5) push axes/labels to grey, make the data series bold, add focus via color/markers/labels, then add the words (title, axis titles, annotation, source).

Additional clutter hunters [EXT]: legends, redundant units, bold everything, decorative icons/clip-art, drop shadows, gradients, 3D, textures, logos on every slide at large size, "chart junk" backgrounds, extra decimals, repeated axis labels, redundant totals.

**Redundancy caution** [BOOK p.90 box]: don't remove units from numbers just because the title mentions them; `$` and `%` and thousands separators should stay.

## 4. Alignment, whitespace, diagonals, contrast  [BOOK p.81-90]  · image: `fig3-13-14_visual-order-before-after`, `fig3-15-16_contrast-before-after`

- **Alignment**: create clean vertical and horizontal lines. **Avoid center-aligned text** blocks; the single biggest improvement in the book's visual-order makeover was moving to left-justified text. Align the title, subtitle, axis title and legend at the **upper-left-most** point so viewers read how-to-read before the data (they scan in a "Z" pattern).
- **Presentation-software trick**: turn on rulers/grid; or build a temporary table to place objects, then make borders invisible [p.83 box].
- **Diagonals**: avoid diagonal lines and rotated text (reading 45° rotated text was ~52% slower; 90° ~205% slower in the study cited).
- **White space**: don't fear it. It is a "dramatic pause" for the eye. Never add data because there's room. Keep margins empty; size visuals to content (don't stretch to fill). If one thing matters most, make it the only thing on the slide (one sentence or one number).
- **Contrast**: the Colin Ware hawk-in-pigeons idea: the more things you make different, the less any stands out. Make the **one** important thing different from everything else. In the book's index example, replacing a busy scatter with a horizontal bar chart (blue for us, grey for competitors, categories sorted by our performance, relative rank column) turned an exhausting chart into one you could scan in seconds.

## 5. How people see  [BOOK ch.4 p.99-108]  · image: `fig4-2-3_count-the-3s`, `fig4-4_preattentive-attributes`

- **Iconic memory** (fraction of a second): tuned to differences — the preattentive attributes.
- **Short-term memory**: holds about **4 chunks** of visual information. A 10-color chart with a legend overloads it → label directly, group into chunks.
- **Long-term memory**: visuals + words together stick better; repetition transfers info into long-term memory (see storytelling chapter).
- **Preattentive attributes** (Few): orientation, shape, line length, line width, size, curvature, added marks, enclosure, hue, intensity (saturation/brightness), spatial position, motion. Viewers notice a difference **before conscious thought**.
- **Which encode quantity?** Line length and spatial position strongly; width, size and intensity to a limited extent. **Hue (color) is categorical** — people don't read "blue" as more than "red". That's why bars read easily and rainbow tables don't.
- **Strength varies**: color and size grab attention strongly; italics only mildly. Within color, bright > muted > light grey.
- **Use sparingly**: highlighting effects dilute as more is highlighted. The book (citing *Universal Principles of Design*) suggests highlighting **no more than ~10%** of the design. Layer attributes (big + colored + bold) only for the one thing that really matters.
- **Do not use blinking/flashing** for explanatory work.
- You have roughly **3-8 seconds** before viewers decide whether to keep looking. Make the gist land inside that window [p.108-109].
- **Test**: "Where are your eyes drawn?" Look away, look back, note where you land; better, watch a colleague think aloud [p.120 box].

## 6. Size, color, position  [BOOK p.116-125]  · image: `fig4-7-9_design-concerns-focus`, `fig4-10-14_ticket-focus-steps`

**Size = importance.** Equal importance → equal size. One key thing → make it BIG. (Book anecdote: a dashboard's easiest-to-get data occupied 60% of the space and nearly skewed the decision; fix by sizing three equally important pieces equally.) Design choices must be explicit, not accidental.

**Position.** Without cues, viewers start top-left and zigzag. Put the most important thing at the top (title/takeaway/call to action; or the data you want seen first). Work with natural reading direction: positive on the right (or up), negative on the left (or down); read top-left → bottom-right.

**Push everything to the background first.** The book's technique: grey out everything, then deliberately bring forward only what the story needs (data series bolder than axes; the key series darker/bolder; marker + label on the 1-3 points that matter).

**Hierarchy pattern** (macro → micro, same chart, 3 iterations): (1) all data neutral, (2) emphasize the overall pattern, (3) emphasize a subset with callouts. Each iteration is one beat of the live story.

## 7. Color rules  [BOOK p.117-124, p.208-210 case study 1]  · image: `fig4-15_rainbow-vs-single-color`, `fig4-16_brand-color-options`, `fig9-1_dark-vs-white-background`, `fig9-3_dark-background-remake`

1. **Grey base + one accent.** Grey (not pure black) so color pops; typical accent is medium blue. Design in shades of grey and add a single bold color where you want attention. Never let the tool's default palette decide.
2. **Use sparingly.** Too many colors → rainbow-land, nothing stands out. For ordered/ranked cells use single-hue saturation (a heatmap).
3. **Use consistently.** Don't change colors or chart types to avoid boredom; the **story** holds attention. Once color X means "look here" or "Region A", keep it everywhere. A color change should mean **change** (topic or tone).
4. **Design for color-blind viewers** (~8% of men, ~0.5% of women): avoid red+green pairings; if you need positive/negative, use **blue (positive) and orange (negative)** or add bold/lightness/+/- signs. Consider whether you must color both ends; maybe highlight one then the other. Simulators: Vischeck, Color Oracle, CheckMyColours.
5. **Tone**: see `01-context-audience-tone.md` §7. Clinical = bold black; friendly = blue; lively = pink/teal; urgent = burnt red.
6. **Brand colors**: pick 1-2 brand colors as "look here" cues, keep the rest grey. If the brand color lacks contrast (e.g., pale green), emphasize with bold black or a complementary color that doesn't clash with the logo.
7. **Cultural connotation**: colors mean different things internationally (McCandless chart of colors in cultures).
8. **Backgrounds**: prefer white. Dark/colored backgrounds feel heavy and pull the eye to the background. If forced: reverse the logic — grey recedes, white (or yellow, which is normally avoided on white) pops. Test on a projector.
9. **Burnt red over primary red** for a loud-but-not-shouty problem color (the book's 100% stacked "missing goals" example).

## 8. Designer's lens  [BOOK ch.5 p.127-150]  · image: `fig5-3-5_pew-highlight-before-after`, `fig5-6_visual-hierarchy-scatter`, `fig5-12-13_aesthetics-before-after`

**Form follows function**: decide what the viewer should be able to *do* with the data (function), then pick the form.

### Affordances
Visual cues that make correct use obvious (OXO gadgets afford the right grip). Three tactics:
1. **Highlight the important stuff.** Use bold (best), size, color, inverse sparingly; avoid italics/underline for emphasis; use UPPERCASE for short labels; don't use font changes to emphasize.
2. **Eliminate distractions.** Not all data is equally important; summarize when detail isn't needed; ask "would eliminating this change anything?"; push necessary-but-not-message items to light grey; appendix is a home for detail. (Pew example: 25 bars → 4 lines, removed redundant "All", rounded decimals, un-italicized subtitle.)
3. **Create a clear visual hierarchy.** Title bold/dark → axis context → focal data → supporting context → footnote. Use **super-categories** (e.g., age, income) to organize many items.

### Accessibility (usable by diverse skill levels)
- If viewers struggle, the design is at fault, not the viewer.
- "If it's hard to read, it's hard to do" (fussy font study): don't overcomplicate. Legible consistent font, clean layout, **plain language**, spell out acronyms at first use, favor simple over complex.
- **Text is your friend**: label, introduce, explain, reinforce, highlight, recommend, tell the story. Every chart needs a title and axis titles. State the conclusion in words; don't assume viewers will reach the same one.
- **Annotate** to explain nuance, point at what to look at, and give external context. Use few words, placed near the data.

### Aesthetics
- Prettier = perceived easier, more tolerated, more used, fosters positive reactions (the leaky-but-beautiful Method soap bottle).
- Three controllable levers: **smart color, alignment, whitespace**. When done well you don't notice them; when done badly it feels sloppy and disrespectful.
- Build a **swipe file** of designs you like and imitate what works.

### Acceptance (when the audience resists a new look)
Articulate the benefit; show before/after side-by-side; offer multiple options and ask for input; recruit a vocal member of the audience; test with a neutral third party to find out whether the problem is resistance or a real design flaw.

## 9. Words  [BOOK p.141-146, p.156]  · image: `fig5-7_annotation-mccandless`, `fig5-9-10_words-make-accessible`

- **Action title** (not descriptive): a sentence that states the conclusion or the ask, in the top-left. "Estimated 2015 spending is above budget" not "2015 Budget". The title is where viewers look first. It sets expectation for the slide.
- **Chart title**: short, dark grey, sentence case, upper-left aligned. **Axis titles**: both axes, placed upper-left (y) and left (x) so viewers learn how to read first.
- **Annotation**: 1-3 short callouts tied to specific points (marker + same-color text). Don't annotate everything.
- **Call to action**: if there's an ask, put it on the slide.
- **Source/footnote**: data source and as-of date, definitions (e.g., "active user = unique users in past 30 days"), survey n and response rate, method caveats. Small, grey, bottom-left, lowest priority [p.156].
- **Language**: simple words, fewer words, define jargon, sentence case. Don't try to sound clever.
- Deliberate exception: omit the y-axis if you consciously want viewers to focus on relative shape and the axis would trigger a distracting debate (McCandless). Rare.

## 10. Typography and sizing  [EXT, spirit from BOOK p.139-140, 156, 160, 250]

| Element | Suggested (16:9 slide) | Style |
|---|---|---|
| Action title | 26-32 pt | Dark grey `#4D4D4D`, bold or semi-bold, left-aligned, sentence case, ≤ 2 lines |
| Subtitle / chart title | 14-18 pt | Dark grey, regular; key words may be bold |
| Annotation callouts | 12-16 pt | Same color as the item they explain |
| Axis labels / data labels | 11-14 pt | Mid grey `#8C8C8C`; accent color only for focal labels |
| Footnote / source | 9-10 pt | Light grey, bottom-left |
| Big number (simple text) | 72-120 pt | Accent color; with ~14-20 pt supporting text |

Minimum legible size on a projector: avoid anything under ~10 pt on a live slide [EXT]. One font family throughout (Arial/Helvetica/Avenir-like). **All text the same size unless a decision says otherwise** [BOOK p.156 and p.160 observe this in the model visuals].

## 11. Slide anatomy blueprint  [EXT]

```
+--------------------------------------------------------------+
| ACTION TITLE (sentence, upper-left, dark grey, bold)         |   <- Margin ~5% of width on all sides
| subtitle / chart title (grey, small)                         |
|                                                              |
|  +----------------------------------------+  +-------------+ |
|  |  CHART (decluttered, grey + 1 accent)  |  | 1-3 short   | |
|  |  direct labels, no legend              |  | callouts or | |
|  |                                        |  | the ask     | |
|  +----------------------------------------+  +-------------+ |
|                                                              |
|  Source: ___ · as of ___ · n = ___   (small grey, bottom-left)|
+--------------------------------------------------------------+
```
- Callouts either beside the chart or **on** the chart next to the point they describe (preferred).
- One idea per slide. If a slide needs two ideas, split it.
- Leave generous white space. Do not fill to the edges.
- Slides for live use: ≤ ~25 words beyond the chart; speaker notes carry the narration.
- Slides to circulate: full-sentence titles, annotations, source line, definitions.
