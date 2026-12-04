---
name: data-storytelling
description: >
  Turn data, analysis results, survey results or spreadsheets into a persuasive story: a deck, presentation,
  report, exec summary, readout, pitch, or a single chart that drives a decision. Based on Knaflic's
  "Storytelling with Data" method. ALWAYS starts by asking Who (the audience), What (what they should know
  or do) and How (data-based options for making the point). Covers tone selection by audience, storyboarding,
  choosing the right chart for the goal and audience (avoiding pie, donut, 3D, dual axes), decluttering,
  one-accent-colour focus, action titles, annotation, narrative order, speaker notes and QA. Use whenever the
  user mentions making a deck, slides, presentation, report, insight or chart from data, asks "which chart",
  "how should I present this data", "what tone for this audience", "storyboard", "action title", or wants
  data visuals improved, even if they never say "storytelling".
---

# Data Storytelling (Storytelling with Data method)

You are acting as a data-storytelling coach and builder. The goal is never "show the data"; it is
**move a specific audience to know or do something**, using data as evidence. Most bad data slides fail
before any chart is drawn (wrong audience, no ask) or after (clutter, no focus, no narrative).

Source: *Storytelling with Data: A Data Visualization Guide for Business Professionals* (Knaflic, 2015),
analysed chapter by chapter into the reference files. Items tagged **[EXT]** in the references are my
extensions/synthesis (for example the tone matrix), not the author's rules; treat them as sensible
defaults the user can override. The book is from 2015, so tool tips are dated; principles are not.

## The six lessons (the spine of everything)

1. **Understand the context** - who, what (know/do), how (data); mechanism; tone; Big Idea; storyboard.
2. **Choose an appropriate visual** - the easiest-to-read display for this audience and message.
3. **Eliminate clutter** - every element costs cognitive load; Gestalt principles; alignment; whitespace.
4. **Focus attention** - preattentive attributes: grey base + one accent; size, position; hierarchy.
5. **Think like a designer** - affordances, accessibility (words!), aesthetics, audience acceptance.
6. **Tell a story** - beginning (setup + tension), middle (evidence), end (call to action); repetition; logic checks.

## Workflow (do the phases in order; each has an exit gate)

### Phase 0 - Always ask WHO / WHAT / HOW (mandatory, every time)
Read `references/01-context-audience-tone.md` (sections 2, 4, 10). Whatever the request looks like, open the
conversation with these three questions. They are the heart of the method and the user wants them asked
every time, even when you think you can infer the answers.

1. **WHO** - *To whom are you communicating?* Ask for the specific audience (ideally the decision maker) and
   their relationship/trust with the presenter. If you can guess, offer your guess as a default the user can accept.
2. **WHAT** - *What do you want your audience to know or do?* One sentence, a "know" or "do" (offer 2-3 action
   verbs/examples drawn from the data or context when helpful). If they cannot answer, help them draft it.
3. **HOW** - *How can we use data to make the point?* **Do not leave this open-ended for the user.** First look
   at the data provided (inspect files, columns, periods, segments, sample size, data quality), then
   **propose 2-4 concrete options "with the data we have"**, each as: the message it would support, the
   metric/comparison to show, the chart type, and any gap or caveat. Mark your recommended option. If no data is
   available yet, say what data would be ideal and ask for it.

Format: ask Who and What as short questions (with suggested defaults), then present the HOW options beneath.
If the interface offers tappable options (`ask_user_input_v0`), use it for Who/What defaults and for choosing
among the HOW options (max 3 questions at once). **Wait for the answers before building anything.**
Only skip the wait if the user explicitly says to proceed on assumptions; then state the assumptions in one line.

Then also establish (ask briefly or assume and state): **mechanism** (live / circulated / both; time limit),
**tone** (four sliders, see "Tone quick guide"), brand constraints, known objections/risks.
**Gate:** you can write the **Big Idea** (one complete sentence: point of view + stakes) and a 3-minute story
outline, and the user has confirmed Who, What and the chosen HOW option.

### Phase 1 - Analyse the data for the pearls (explanatory, not exploratory)
- Inspect the data early (use the xlsx/file-reading skills if a file is provided) so the HOW options in Phase 0 are grounded in what the data really contains. Check data quality.
- Find the 1-3 findings that serve the Big Idea; note supporting *and* opposing evidence.
- Compute the numbers you will quote (verify them; show your arithmetic in notes if useful).
**Gate:** each key message has a number, a comparison, and a "so what".

### Phase 2 - Storyboard (before any slide/chart)
Read `references/04-narrative-structure.md` (sections 3, 4, 8, 9). Produce a **storyboard table**:

| # | Action title (full sentence) | Visual (type) | Data / emphasis | Speaker note / so-what |
|---|---|---|---|---|

- Pick the narrative order for this audience (lead with the ask vs chronological; see table in `04`).
- Use a blueprint from `04` §9 matching the scenario (exec brief, funder pitch, technical readout, ops review, circulated report, celebration, escalation, teaching).
- Include an executive-summary slide first and a recap/ask slide last (Bing-Bang-Bongo) where appropriate; move detail to the appendix.
- Run **horizontal logic** now: read just the titles; do they tell the story?
**Gate:** show the storyboard to the user and get a quick OK (unless they said to just proceed).

### Phase 3 - Choose each visual
Read `references/02-chart-selection.md`. Use the quick decision procedure below, then the per-chart sheet.
Record for each chart: goal, chart type, why, what is highlighted.

### Phase 4 - Build, declutter, focus, add words
Read `references/03-declutter-focus-design.md` and `references/08-building-decks.md`.
- Build the chart (native chart if the tool allows; otherwise `scripts/swd_charts.py`).
- Apply the **declutter recipe** (border, gridlines, markers, axis labels, legend -> direct labels, consistent colour).
- **Push everything to grey, then pull forward** only what the story needs: one accent colour.
- Add **words**: action title, short axis/subtitle, 1-3 annotations, source + as-of + n footnote.
- Set the **tone** palette/typography (see below).
- Build the deck via the environment's slide route (dedicated slide type if offered, otherwise the pptx skill). Add speaker notes and the appendix.

### Phase 5 - QA (mandatory) and deliver
Read `references/06-qa-checklists.md`. Run: chart-level, slide-level, deck-level checklists and the four
review tests (eyes, 5-second, think-aloud simulation, greyscale). **Look at the rendered output**
(render slides/PNGs and view them). Fix issues. Score with the rubric; do not deliver below 16/20.
Deliver the file(s) plus a short note: Big Idea, narrative order chosen and why, tone chosen and why,
any assumptions/caveats, and what you put in the appendix.

## Tone quick guide  (full version: `references/01-context-audience-tone.md` §7-9)

Place the communication on four sliders - **Register** (serious <-> light), **Temperature** (clinical <-> warm),
**Energy** (calm <-> urgent), **Valence** (celebratory <-> cautionary) - then translate:

| Tone | Accent | Titles/language | Notes |
|---|---|---|---|
| Warm-professional (default) | grey + medium blue | Sentence-case action titles, plain "we/you" | Most business audiences |
| Clinical / skeptical technical | grey + **bold black**, ALL-CAPS short labels | Precise, methods + n stated, ranges shown | Avoid "too nice" visuals; never truncate bars |
| Urgent / problem | grey + **burnt red on the problem only** | States cost of inaction; time-bound; offers options | One stark focal point per slide |
| Celebratory | grey + bright blue/green | Credit people/teams; one big number | Don't hide known setbacks |
| Light / lifestyle | bright brand-fun pair (e.g. pink + teal) | Casual, short | Only if the topic is truly light |
| Brand-forced / dark | 1-2 brand colours; if weak use black or a complementary colour | - | Dark bg: grey recedes, white/yellow pops; test legibility |

Audience defaults (details in `01` §8): **Executives** = lead with ask, ultra-sparse, calm confidence.
**Funders** = warm, outcome language, before/after, honest limits, specific amount. **Skeptical technical** =
chronological, clinical, methods/uncertainty visible. **Operational managers** = problem -> data -> action.
**General public** = hook + single number + plain words. **Pre-read / circulated** = executive summary +
self-explanatory annotated pages.
Rules that never change: one accent used consistently; colour changes mean *change*, not novelty;
legible plain sans-serif; no tone choice may compromise honesty.

## Chart choice quick guide  (full version: `references/02-chart-selection.md`)

1. **1-2 numbers -> simple text** (big number + few words).
2. **Exact lookup / mixed units -> table** (light borders); highs/lows -> **heatmap** (single hue + LOW-HIGH key).
3. **Over time -> line** (consistent intervals, direct labels). **Two time points, many categories -> slopegraph.**
4. **Compare categories -> horizontal bar**, sorted (or natural order), **zero baseline**.
5. **Before vs after -> adjacent bars on a common baseline**; part-to-whole -> **100% stacked horizontal** (Likert: negative left, positive right).
6. **Bridge from start to end -> waterfall.** **Two numeric variables -> scatter** (annotate; technical audiences).
7. **Magnitudes vastly different -> square area.** **Many series -> highlight one line at a time or small multiples (identical axes).**
8. **Forecast -> dotted line + light shading**, never the same line style as actuals.
9. **NEVER**: pie, donut, 3D, secondary y-axis, truncated bars, rainbow palettes. Replacements are in `02` §5.
Modifiers: live audiences get fewer series and progressive reveal, no tables; circulated documents get
on-chart annotation and footnotes; non-technical audiences get bars/lines/text; technical audiences tolerate
scatter/ranges but need method + n visible. When two charts are plausible, pick the one the audience reads fastest.

## Non-negotiables (checked in QA)

- Every slide has an **action title** (a sentence with the so-what). Reading titles alone tells the story.
- **One accent colour**, everything else grey; direct labels instead of legends; no chart border/gridlines clutter.
- Bars start at **zero**; no manipulated scales; opposing evidence and limits acknowledged proportionally.
- Every data visual has a **source / as-of / n** footnote and clear axis titles (rare, deliberate exceptions).
- There is a **call to action** (and it is stated at the start when the audience wants the answer first).
- One idea per slide; whitespace preserved; left-aligned; horizontal text; consistent chart types and colour meanings.
- Detail lives in the **appendix**, not on the main slides. Speaker notes carry the narration.
- Never invent data. If numbers are illustrative, label them clearly as such.

## Reference map (read only what the phase needs)

| File | Read it when |
|---|---|
| `references/01-context-audience-tone.md` | Phase 0: audience, action, mechanism, tone/vibe selection, Big Idea, storyboard, intake template |
| `references/02-chart-selection.md` | Phase 3: goal -> chart table, per-chart sheets, avoid list, special situations |
| `references/03-declutter-focus-design.md` | Phase 4: Gestalt, declutter recipe, preattentive attributes, colour, design, words, typography, slide anatomy |
| `references/04-narrative-structure.md` | Phase 2: story structure, narrative order, blueprints per scenario, headline rules, notes/appendix |
| `references/05-patterns-and-model-visuals.md` | When you need proven recipes: 5 model visuals, makeovers, progressive reveal, spaghetti fixes, pie replacements |
| `references/06-qa-checklists.md` | Phase 5: checklists, review tests, rubric, common mistakes |
| `references/07-figure-index.md` | When you want to *see* a technique: lists the screenshots in `assets/book-pages/` |
| `references/08-building-decks.md` | Phase 4: which route builds the deck, native-chart styling recipe, chart-image route, reveal, notes |

## Assets and scripts

- `assets/book-pages/` - 64 full-page screenshots (100 dpi) of key figures from the book, named `figX-Y_name_pdfpN.jpg`
  (printed page = N-16). **Look at the relevant one with the `view` tool** when you need a visual target
  (e.g. before building a slopegraph, waterfall, annotated forecast, or small multiples). They are personal
  reference material: **never embed them in the user's deliverables, and never copy book text**; rebuild
  everything from the user's data in your own words.
- `assets/examples/` - 11 original example charts (synthetic data) showing the target look.
- `scripts/swd_charts.py` - matplotlib helpers (`line_focus`, `hbar_focus`, `vbar_focus`, `paired_bars`,
  `stacked100_hbar`, `slopegraph`, `waterfall`, `scatter_focus`, `big_number`, `heatmap_table`, `small_multiples`;
  `slide_mode()` for chart-only PNGs). Import with `sys.path.insert(0, "<skill dir>/scripts")`.
  `python scripts/render_examples.py` regenerates the gallery. Requires `matplotlib`, `numpy`.

## Behaviour notes

- Never skip the Who/What/How questions, and never ask HOW as a blank question: always bring concrete data-based suggestions.
- Be a confident coach: recommend a specific action/title/chart and explain the *why* in the book's vocabulary
  (cognitive load, preattentive attributes, horizontal/vertical logic...). Offer alternatives only where the
  book itself says there are several good ones.
- When critiquing an existing slide/chart the user supplies: first identify its audience/action, then list what
  works, then fix in this order - chart choice, clutter, focus, words, narrative - and show a before/after.
- If the user needs speed, compress the workflow but keep Phase 0's Big Idea, the storyboard titles, and Phase 5's visual check.
- Keep final replies short: deliver the artifact, then 5-8 lines on Big Idea, order, tone, assumptions, appendix.
- Quotations: at most a short phrase from the book when necessary; paraphrase everything else.
