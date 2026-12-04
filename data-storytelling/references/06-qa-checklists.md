# 06 · QA checklists, critique rubric, common mistakes

Run these at the end of every build. Each item traces to the book; page numbers are printed-book pages.

## Contents
1. Pre-build gate (context)
2. Chart-level checklist
3. Slide-level checklist
4. Deck-level checklist
5. Four review tests
6. Critique rubric (score 0-2 per row)
7. Common mistakes → fixes
8. How to give/receive feedback with this vocabulary

---

## 1. Pre-build gate (do NOT start charts until all are ✔)

- [ ] Audience is specific (a person/role, ideally the decision maker), not "stakeholders".
- [ ] Relationship/credibility with the audience is known.
- [ ] The **action** is a clear "know" or "do" sentence.
- [ ] Mechanism known: live / circulated / both; time limit known.
- [ ] Tone chosen deliberately (see `01` §7) incl. brand constraints.
- [ ] **Big Idea** written: complete sentence, unique POV, stakes.
- [ ] **3-minute story** drafted.
- [ ] Storyboard (headlines + visual sketch) agreed.
- [ ] Data identified, source and as-of date known; opposing/limiting data considered.

## 2. Chart-level checklist

**Right chart?**
- [ ] Two numbers or fewer → text, not a chart.
- [ ] Chart type matches the relationship (see `02` §2) and is the easiest for this audience.
- [ ] No pie / donut / 3D / secondary axis. If one is present, there is a written reason.
- [ ] Bars start at **zero**. Line baselines are honest and noted if non-zero.
- [ ] Time axis intervals are consistent.
- [ ] Categories ordered logically (natural order or value-sorted).
- [ ] Forecast visually distinct from actual.
- [ ] Multi-series charts limited; spaghetti avoided.

**Clutter removed?**
- [ ] No chart border, no background fill, no heavy gridlines (or thin light grey).
- [ ] No unnecessary markers.
- [ ] Axis labels clean (no trailing zeros, horizontal text, units retained).
- [ ] Legend replaced with direct labels.
- [ ] Axis lines/labels pushed to grey.
- [ ] No 3D, shadows, gradients, clip-art.

**Focus?**
- [ ] One accent color on the focal data; everything else grey.
- [ ] Size/weight/position reinforce the importance order.
- [ ] Markers/labels only on points that matter.
- [ ] ≤ ~10% of the visual is highlighted.
- [ ] Color is used consistently with the rest of the deck.
- [ ] Color-blind safe (no red/green only; blue/orange alternatives).

**Words?**
- [ ] Chart has a title (and axis titles) — or a documented reason not to.
- [ ] Conclusion stated in words (action title or callout).
- [ ] Annotation is short and attached to the point.
- [ ] Source, as-of date, n, definitions in a small footnote.
- [ ] Jargon defined; acronyms spelled out.

**Aesthetics?**
- [ ] Left-aligned text; elements share clean left/top edges.
- [ ] Whitespace preserved; margins empty; chart not stretched to fill space.
- [ ] No diagonal text/lines.
- [ ] Consistent fonts and sizes.

## 3. Slide-level checklist

- [ ] **Action title** = sentence stating the so-what (top-left).
- [ ] One idea.
- [ ] **Vertical logic**: title ↔ visual ↔ words reinforce each other; nothing extraneous.
- [ ] For live: ≤ ~25 words besides chart; no tables; no reading aloud needed.
- [ ] For circulated: the "so what" is fully readable without a presenter.
- [ ] Footnote present when data is shown.
- [ ] Animation limited to Appear/Disappear.
- [ ] Speaker notes drafted.

## 4. Deck-level checklist

- [ ] **Horizontal logic**: reading only titles tells the whole story.
- [ ] **Reverse storyboard** matches the original storyboard (or the change is intentional).
- [ ] Beginning sets context + tension; middle develops and convinces; end has a clear **call to action**.
- [ ] Narrative order matches audience relationship (lead with ending vs chronological), and the presenter says which.
- [ ] Executive summary up front and recap at end (Bing–Bang–Bongo) where appropriate.
- [ ] Consistent color meaning and chart type for the same info.
- [ ] Appendix holds the detail; main flow holds only what the story needs.
- [ ] Opposing evidence or limits acknowledged proportionally.
- [ ] No data placed just because there was room.
- [ ] Tone matches the audience (palette, language, density).

## 5. Four review tests (run all four)

1. **Eyes test** [BOOK p.120]: look away, look back; where do your eyes land first, second, third? Matches the intended hierarchy?
2. **5-second test** [BOOK p.108]: can a viewer state the point in ~5 seconds?
3. **Think-aloud test** [BOOK p.69, 245]: a colleague narrates what they see/ask. (When acting as Claude, simulate it: describe, as a first-time viewer, what you see first and what questions arise, then fix.)
4. **Squint/greyscale test** [EXT]: convert the slide to greyscale or blur it; the focal element should still stand out and the layout should still look organized.

Also: **optometrist approach** [BOOK p.245] — make a copy, change one thing, compare A vs B, keep the better; repeat.

## 6. Critique rubric (0 = missing, 1 = partial, 2 = solid)

| Dimension | Question | Score |
|---|---|---|
| Audience fit | Is the content, order and tone chosen for this specific audience? | |
| Message clarity | Is there one clear Big Idea and an explicit ask? | |
| Chart choice | Is each chart the simplest correct choice? | |
| Honesty | Baselines, scales, context, caveats all honest? | |
| Clutter | Everything non-essential removed or greyed? | |
| Focus | Does the eye go where the story needs it? | |
| Words | Action titles, labels, annotations, sources? | |
| Narrative | Clear beginning-middle-end with tension and a call to action? | |
| Consistency | Colors, chart types, type sizes consistent? | |
| Aesthetics | Alignment and whitespace tidy? | |

16-20 = ready; 11-15 = revise; ≤ 10 = rebuild from the storyboard.

## 7. Common mistakes → fixes

| Mistake | Why it hurts | Fix |
|---|---|---|
| Starting in PowerPoint | Slide-generating mode; attachment | Storyboard on paper/Post-its first |
| Showing all the exploratory charts | Audience reopens every oyster | Pick the pearls; appendix the rest |
| Descriptive titles ("Q3 Sales") | Viewer must discover the point | Action titles |
| Default chart settings | Clutter; rainbow colors | Declutter recipe + grey/accent palette |
| Legend + rainbow | Back-and-forth work | Direct labels; one accent |
| Pie/donut/3D | Hard to read, distorts | Bars, text, 100% stacked |
| Truncated bar axis | Misleads; credibility loss | Zero baseline |
| Secondary y-axis | Ambiguous; implies relation | Direct label or split charts |
| Changing colors/chart type for novelty | Relearning cost; false "change" signal | Keep consistent |
| Highlighting everything | Dilutes emphasis | Highlight ≤ ~10% |
| Center-aligned blocks | Ragged edges, sloppy | Left-align, share edges |
| Rotated/diagonal text | 52-205% slower reading | Abbreviate; horizontal bars |
| Filling whitespace with more data | Overload | Add only with purpose |
| Dense slide in a live talk | Audience reads, stops listening | Sparse slide + voiceover; progressive reveal |
| Reading slides aloud | Teleprompter effect | Notes + rehearsal |
| One-sided data | Discerning audience pokes holes | Include limits and counter-evidence |
| No call to action | "Interesting" then nothing | State the ask on the final (and often first) slide |
| Reshuffling category order between slides | Mental tax | One fixed order; vary color/callouts |
| Fancy fonts | Perceived harder, lower follow-through | Plain, legible sans |
| Forgetting source/as-of date | Credibility gap | Footnote every data slide |
| Ending without recap | Message may not stick | Bongo: recap + ask |

## 8. Feedback vocabulary (to explain choices to the user)

Use the book's terms so the user can reuse them: *cognitive load, clutter, signal vs noise, Gestalt (proximity, similarity, enclosure, closure, continuity, connection), preattentive attributes, visual hierarchy, affordances, accessibility, aesthetics, Big Idea, 3-minute story, storyboard, horizontal/vertical logic, Bing-Bang-Bongo, action title, explanatory vs exploratory*.
