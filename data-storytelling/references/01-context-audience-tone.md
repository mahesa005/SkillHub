# 01 · Context, audience, and tone

Read this FIRST, before touching any data or any chart. In Knaflic's method, success in data
storytelling "does not start with data visualization" — it starts with understanding the situation.
Skipping this step is the #1 cause of rework.

Legend used in this file
- **[BOOK]** = taken from *Storytelling with Data* (Knaflic, 2015). Page numbers are the book's printed pages.
- **[EXT]** = my extension/synthesis built on top of the book's principles. Useful, but it is judgment, not the author's rule. Treat as defaults you may override with the user's own preferences.

## Contents
1. Exploratory vs explanatory
2. Who / What / How (the context triangle)
3. The communication mechanism continuum
4. Consulting questions (intake)
5. 3-minute story and Big Idea
6. Storyboarding
7. TONE & VIBE: how to choose it from the audience
8. Audience archetype matrix
9. Palette / typography / language recipes per tone
10. Intake template (copy/paste)

---

## 1. Exploratory vs explanatory  [BOOK ch.1 p.19-20]

- **Exploratory** analysis = hunting for pearls: you open ~100 oysters (test many hypotheses) to find maybe 2 pearls.
- **Explanatory** analysis = you already know the pearl; you explain it to someone.
- The classic mistake: showing the audience all 100 oysters as proof of effort. That forces them to re-open every oyster.
- A deck/story is ALWAYS explanatory. If you only have exploratory charts, stop and decide the 1-3 pearls first.
- Warning [BOOK p.112 box]: highlighting one thing makes other things harder to see. That is a feature in explanatory work and a bug in exploratory work.

## 2. Who / What / How  [BOOK ch.1 p.20-26]

Answer these in order. Do not pick a chart until **Who** and **What** are written down in one or two sentences.

### WHO — the audience
- Be as specific as possible. Avoid "internal and external stakeholders" or "anyone who might be interested". Trying to speak to everyone means speaking well to no one.
- If several audiences exist, make several communications (or at least different cuts). Identify the **decision maker** to narrow it.
- Also define **you**: do they already trust you as the expert, or must you build credibility first? This changes the story order and when data appears.
- Nancy Duarte's framing [BOOK p.22]: make the audience the **hero** of the story; you are the guide.

### WHAT — the action
- You must always want the audience to **know** or **do** something. If you can't say it in one sentence, reconsider whether to communicate at all.
- Be confident: the analyst is usually the subject-matter expert. Make a specific observation/recommendation; even a "wrong" recommendation triggers a productive conversation, while "here's some data, interesting, huh" triggers nothing.
- If an explicit recommendation is inappropriate, **propose next steps** so the audience has something to react to.
- Action-verb thought starters [BOOK p.23]: accept, agree, begin, believe, change, collaborate, create, defend, differentiate, empathize, empower, encourage, engage, establish, examine, facilitate, implement, influence, invest, learn, persuade, plan, promote, pursue, recommend, secure, simplify, start, support, try, understand, validate.

### HOW — the data (only now)
- Data is **supporting evidence** for the story, not the story.
- Don't hide the non-supporting data [BOOK p.27 box]: a one-sided story is misleading and a discerning audience will poke holes. How much opposing data to include depends on trust and situation.

## 3. Communication mechanism continuum  [BOOK p.23-26]

```
LIVE PRESENTATION  <------------------------------------------>  WRITTEN DOC / EMAIL
you control the pace & focus                        audience controls how they read
sparse slides; you answer questions                 denser; must pre-answer questions
```

| Dimension | Live presentation | Circulated document / pre-read / leave-behind |
|---|---|---|
| Control of attention | You (use progressive reveal) | Audience (must guide with layout + color + text) |
| Detail on the slide | Minimal; detail lives in your voice and the appendix | Higher; every slide's "so what" must be written |
| Tables | Avoid (people read and stop listening) | Acceptable, especially in appendix |
| Narrative | Spoken, reinforced by slide words | Entirely written; action titles carry it |
| Typical failure | Slides used as teleprompter | "I have no idea what I'm meant to get out of this" |

- The **slideument** (one deck serving both) is the common compromise. Strategy from the book: build the final annotated version as the "resting" state of the slide, and use simple Appear/Disappear animation (or a series of slides) to reveal pieces live. See `05-patterns-and-model-visuals.md` → "Progressive reveal".
- Live: **practice**. Don't read slides aloud. Write speaking notes per slide, rehearse out loud, give a mock presentation to a friend [BOOK p.25].

## 4. Consulting questions (intake when someone else requested the work)  [BOOK p.28-29]

Ask (or answer for yourself) before building anything:
1. What background information is relevant or essential?
2. Who is the audience / decision maker? What do we know about them?
3. What biases might make them supportive of, or resistant to, the message?
4. What data is available that would strengthen the case? Is the audience familiar with it or is it new?
5. Where are the risks — what could weaken the case and should be addressed proactively?
6. What would a successful outcome look like?
7. If you had only limited time, or a single sentence, what would you say?

Questions 6 and 7 are the most productive. The desired outcome defines the structure.

## 5. The 3-minute story and the Big Idea  [BOOK p.29-31]

- **3-minute story**: the full narrative you could tell in three minutes without slides (what's the situation, tension, evidence, recommendation). It frees you from slide dependence and lets you survive a shortened agenda slot.
- **Big Idea** (Nancy Duarte): ONE sentence with three properties:
  1. states your **unique point of view**,
  2. conveys **what is at stake**,
  3. is a **complete sentence** (not a topic).
- Weak: "Q3 hiring analysis." Strong: "Our ticket backlog has grown every month since two teammates left, so we need to approve 2 hires to stop service levels from slipping." (illustrative)
- Write the Big Idea before any slides. Every slide must serve it; anything that doesn't goes to the appendix or the bin.

## 6. Storyboarding  [BOOK p.31-33]

- **Don't start in presentation software.** It invites slide-generating mode and emotional attachment to slides you already built.
- Start low-tech (paper, whiteboard, Post-its). Each note = one slide's **headline** (a full sentence) + a rough sketch of the visual. Rearrange to test narrative flow.
- Get stakeholder buy-in on the storyboard if possible, before design work.
- Consider moving the Big Idea/recommendation to the start (see `04-narrative-structure.md`).
- **When Claude does this for the user:** output a text storyboard table (slide #, action-title headline, visual type, key data, speaker note) and confirm it before generating charts/slides. If the user wants speed, show the storyboard and proceed unless they object.

---

## 7. TONE & VIBE — choosing it from the audience

What the book actually says [BOOK]:
- Tone is one of the four context questions (p.26): *celebrating a success? lighting a fire to drive action? lighthearted or serious?* It drives later design choices.
- **Color carries tone** (p.122-124): a client found Knaflic's grey-and-blue visuals "too nice" for clinical statistical results; swapping to **bold black accents, ALL-CAPS titles and a different font** gave the same data a clinical feel. A lifestyle article on online dating used **hot pink and teal** for a lively tone, which would be wrong for a quarterly business report.
- **Dark backgrounds** feel heavy and pull the eye to the background (p.208, case study 1) but may be required by brand; if used, reverse the contrast logic (grey recedes, white/yellow pop).
- **Fussy fonts raise perceived effort** (p.139-140): people judged an exercise routine as harder and less likely to do when it was set in a cursive-like font. Keep type legible.
- **Cultural color meanings** differ for international audiences (p.123 box).
- **Brand colors**: pick one or two brand-appropriate "look here" colors, keep the rest grey; if the brand color is too pale to pop, use black or a complementary color (p.123-124).

What to do with that [EXT] — a repeatable method to set tone:

**Step A. Place the communication on four sliders** (ask the user, or infer and state your assumption):

| Slider | Left pole | Right pole |
|---|---|---|
| Register | Serious / formal | Light / playful |
| Temperature | Clinical / neutral | Warm / human |
| Energy | Calm / reassuring | Urgent / mobilizing |
| Valence | Celebratory / positive | Cautionary / problem-focused |

**Step B. Translate the sliders into concrete design levers.**

| Lever | Serious · clinical | Warm · professional (book default) | Urgent / problem | Celebratory | Light / playful |
|---|---|---|---|---|---|
| Base color | Grey | Grey | Grey | Grey or very light tint | Grey or white |
| Accent | Bold black (or deep navy) | Medium blue | Burnt/dark red (not fire-engine red) | Bright blue or green + sparing second accent | Hot pink/teal, brand-fun colors |
| Titles | ALL-CAPS short labels, plain action titles | Sentence case action titles | Sentence-case action titles that state the cost of inaction | Sentence-case, affirming headline | Conversational headline |
| Type | Neutral sans, tight | Arial/Helvetica/Avenir-style sans | Same, bolder accent text | Same | Rounder sans allowed, still legible |
| Whitespace | Generous, rigid grid | Generous | Generous; one stark focal point per slide | Generous; one big number | Looser |
| Language | Precise, passive voice avoided, methods stated | Plain, direct, "we/you" | "If we do nothing…", time-bound | "We hit/exceeded…, thanks to…" | Casual, short |
| Annotations | Method + caveats visible | Insight + context | Consequence + ask | Credit + next milestone | Light commentary |

Rules that always hold, regardless of tone [BOOK]:
- One accent color doing the "look here" job, everything else grey; use it **consistently** across the whole deck (p.120-121).
- Tone changes are signaled by color changes; so **don't change colors for novelty** (p.120).
- Never sacrifice legibility or honesty for tone (p.53 ethics box).

**Step C. Check against the audience's relationship to you.** A new, skeptical audience → more clinical, more method, chronological order. A trusting, busy audience → warmer, lead with the ask. See matrix below.

## 8. Audience archetype matrix  [EXT, anchored on BOOK principles]

Use as starting defaults. Always override with what the user tells you about their real audience.

| Audience | What they want | Tone | Story order | Density | Chart defaults | Language | Watch-outs |
|---|---|---|---|---|---|---|---|
| **Executive / board** (time-poor decision makers) | The answer and the ask | Confident, calm, concise; urgent only if truly urgent | Lead with the ending (recommendation) then 2-4 supporting points | Very sparse; 1 idea per slide; appendix for the rest | Simple text, line, horizontal bar, one waterfall for "math" | Plain; numbers with units; no jargon | Don't narrate the method; have backup ready; state the ask on slide 1 |
| **Funder / budget committee** | Evidence of impact and a specific amount | Warm-professional; credible; a bit of human story | Setup → results → ask (or ask first if trust exists) | Sparse-medium | Before/after bar or slopegraph; big numbers | Outcome language ("students improved"), not activity | Show what happens without funding; show limits of the data honestly |
| **Skeptical technical (engineers, scientists, analysts)** | Method, rigor, uncertainty | Clinical, neutral, precise | Chronological/process first, then finding | Medium-dense; show ranges/CI; methods footnote | Scatter, line with ranges, small multiples, tables in appendix | Precise; define terms; state assumptions | Never truncate bar axes; show n; don't oversell; keep "too nice" visuals away (see book's clinical re-skin) |
| **Operational managers / team leads** | What to do this week/month | Practical, direct | Problem → data → action | Medium | Line + highlighted gap, horizontal bars ranked, heatmap tables | Their own KPIs and names | Avoid abstractions; tie every chart to a decision |
| **Client / external stakeholder** | Value for them; professionalism | Polished, warm, brand-aware | Their problem first, your solution second | Medium; self-explanatory slides if circulated | Annotated line, horizontal bars, 100% stacked for survey | Their vocabulary; spell out acronyms | Brand colors: 1-2 accents only; footnote sources |
| **General public / media** | Quick, memorable insight | Warm, human, sometimes light | Hook → key number → context | Sparse, big type | Simple text/number, single bar or line, annotated | Everyday words | Avoid insider terms; consider color-blind and mobile reading |
| **Internal all-hands / celebration** | Pride and shared direction | Celebratory, energetic | Win → how → what's next | Sparse | Big numbers, line with milestone annotations | Credit people/teams by name | Don't hide setbacks if the audience knows them |
| **Alarm / risk escalation** | Understand severity and what to decide | Serious, urgent but not panicked | Lead with the risk and the decision needed | Sparse focal slides + backup | Line with gap highlighted, bar vs target, quadrant scatter | Specific, time-bound, quantify impact | Burnt-red accent only on the problem; offer options, not just alarm |
| **Training / learning audience** | Understand a concept | Patient, clear | Beginning-middle-end with progressive reveal | Sparse per step; build visuals incrementally | Progressive-build line/bar | Define terms once, reuse | Don't change chart type slide to slide; teach the reading once |
| **Self-serve report / pre-read** | Everything needed without you | Neutral-warm | Executive summary → sections → appendix | Higher; annotated final visuals | Annotated charts, small multiples, tables | Complete sentences in titles | Each page must stand alone ("so what" written) |

## 9. Palette / typography recipes  [EXT; accent behaviors from BOOK ch.4]

Hex values are practical starting points, not from the book. The book's own pattern: grey base (not pure black), one medium blue accent, burnt red when something is wrong, orange vs blue for negative vs positive.

| Recipe | Grey scale | Accent(s) | Use |
|---|---|---|---|
| **Default (warm-professional)** | text `#4D4D4D`, secondary `#8C8C8C`, context data `#BFBFBF`, rules `#E0E0E0` | blue `#1F77B4`-ish medium blue, e.g. `#2E6FB7` | Most business decks |
| **Clinical** | same | black `#111111` for emphasis; bold; ALL-CAPS labels | Statistical reviews, regulatory, skeptical technical |
| **Urgent / problem** | same | burnt red `#B5342B` (book: burnt red over primary red) | Risk, misses, backlog |
| **Positive vs negative (color-blind safe)** | same | blue `#2E6FB7` positive, orange `#E0792B` negative | Variance, change, survey positive/negative ends |
| **Celebration** | same | one bright accent (blue/green) + optional second | Wins, milestones |
| **Lively / lifestyle** | white background | brand-fun pairs like hot pink + teal | Only when the topic is genuinely light |
| **Dark background (brand-forced)** | light grey `#CFCFCF` for context, mid-grey for de-emphasis | white or a saturated yellow/cyan pops hardest | Only when brand/template requires it; test legibility on projector |

Typography [BOOK p.139-140, p.250]: one clean sans (Arial/Helvetica/Avenir), consistent sizes. Larger for titles and for key emphasis; smaller for footnotes/sources; **same size for everything else** unless there's a reason. Avoid ornate or cursive fonts. Use bold (not italics/underline) for emphasis; ALL-CAPS only for short labels.

Color-blind safety [BOOK p.121-122]: ~8% of men and ~0.5% of women have color-vision deficiency (usually red/green). Avoid red+green as the only differentiator; add bold, lightness difference, or +/- signs. Prefer blue/orange.

## 10. Intake template (fill before building)

Always ask **WHO** and **WHAT** explicitly. For **HOW**, do not ask an open question: inspect the data and propose 2-4 options (message supported, metric/comparison, chart type, caveat), recommending one.

**HOW options format**
```
Option A (recommended): Message ___ | Show ___ vs ___ | Chart ___ | Caveat ___
Option B: ...
Option C: ...
Data gaps / what else would strengthen it: ...
```

```
AUDIENCE (specific, name the decision maker):
RELATIONSHIP / credibility to date:
ACTION: after this, I need them to  [know | do] ______
MECHANISM: live | circulated | both (slideument)    Time available: ___ min
TONE sliders: Register ___  Temperature ___  Energy ___  Valence ___
BRAND constraints (colors/fonts/template/dark bg?):
KNOWN BIASES / objections:
KEY DATA available + source + as-of date:
RISKS (what could weaken the case):
3-MINUTE STORY (3-6 sentences):
BIG IDEA (1 sentence, POV + stakes):
SUCCESS looks like:
```
