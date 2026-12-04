# House Style

## Canvas

1280 x 720 px per slide, 16:9. Stack slides vertically on a neutral grey page background with a gap and a soft shadow so the user can scroll the whole deck. `@page { size: 1280px 720px; margin: 0 }` plus `page-break-after: always` makes the print come out one slide per page.

1440 x 810 also works if the user prefers a larger canvas. Keep whichever is chosen consistent across the file.

## Colour

Default palette when the user does not specify. Royal blue carries the deck; orange is a
deliberate accent, never a second theme colour.

| Token | Value | Use |
|---|---|---|
| `--blue` | `#072AC8` | Primary. Header text, filled bands, active nav, card header bars, page badge. |
| `--blue-dk` | `#041C8A` | Emphasis inside text, darkest tier of a stack. |
| `--blue-md` | `#3955D3` | List markers, secondary borders. |
| `--pill` | `#A2D6F9` | Section pills above a column group. |
| `--blue-lt` | `#CDE9FB` | Tinted card fill, diagram node fill, soft bands. |
| `--blue-xlt` | `#E8F4FD` | Panel backgrounds, alternating table rows. |
| `--ink` | `#16182B` | Body text. |
| `--gray` | `#6B7280` | Secondary and caption text. |
| `--line` | `#A9D3F2` | Hairline borders. |

**The orange secondary**, `--orange` `#F7941E` with `--peach` `#FBE0CC` as its tint. Reserve it
for three jobs and nothing else:

1. The **proposal side** of a two-sided pair: the "to be" card against the "as is" card, the
   proposed versus the existing.
2. The **component under study** inside a diagram, so the eye finds it without a legend hunt.
3. Two small brand marks: the gradient accent tab beside the title, and the dot on the header rule.

Everything else stays blue. Orange spread across a slide reads as decoration and the signal dies.

A further contrast colour is allowed when content is genuinely two-sided in a negative sense:
deep red `#9B1C1C` for the losing condition on a chart, the unsupported case, the failure mode.
Use it for the negative side only, never decoratively.

## Typography

Poppins throughout, with `'Segoe UI', system-ui, sans-serif` fallback. JetBrains Mono or Consolas for code, field names, and identifiers.

| Role | Size | Weight |
|---|---|---|
| Cover title | 52px | 700, italic, `--blue` |
| Slide title, a 2-5 word label | 28px | 700, upright, `--blue` |
| Kicker above the title (optional) | 12.5px | 600, italic, muted |
| Takeaway line under the rule | 14px | 600, `--blue-dk` |
| Lead sentence under the header | 14.6px | 400 |
| Body and list | 14.2px | 400 |
| `.small` | 13.4px | 400 |
| `.xs`, captions in cards | 12.7px | 400 |
| Figure caption | 11px | 400, italic, muted |
| Big stat | 42px | 700, `--blue` |

The cover title is italic and the content titles are not. That contrast is deliberate: the
cover announces, the content slides label.

Bold is for terms the reader must catch, and it should be `--blue-dk` so it reads as deliberate rather than as shouting. Italic marks foreign or technical terms, which matters in Indonesian decks where English terms are italicised by convention.

## Slide anatomy

```
+--------------------------------------------------+
| |  Slide Title                  [logo]  [ 07 ]    |   header
| |  ------------------------------------           |   rule with dot
|                                                    |
|   Lead sentence, one line, optional                |
|   ------------------------------------------       |   hairline
|                                                    |
|   CONTENT: one purpose                             |   body
|                                                    |
|   Section A  | Section B | Section C | Section D   |   nav
+--------------------------------------------------+
```

- Left accent tab: a 30x56 block flush to the left edge, beside the title, carrying an
  orange-to-blue gradient. It is the deck's brand mark and appears on every content slide.
- Rule under the title: 2px `--blue`, with a small filled **orange** dot at its left end.
- Page badge: **filled blue** square, rounded 5px, white bold text, far top-right. Always present.
- Logo: **cover only**, top right, and never repeated on content slides. Repeating a logo on
  every slide eats the header and adds nothing after the first look.
- Nav: border-top hairline, then equal-width items. Active item is a filled blue pill with white
  text; the rest are muted `#C3CBD6` text on nothing.

## Lead sentence and rule

The thesis reference opens most content slides with one plain sentence, then a horizontal rule separating that sentence from the visual content. It orients the reader in a single beat. Use it whenever the slide's content is not self-explanatory from the title alone.

## Takeaway line

The title is a label and carries no argument, so the argument needs somewhere to live. That is the takeaway line: one sentence sitting directly under the rule, set at 14-15px semibold in `--blue-dk`, with no bottom border of its own.

```css
.lead.takeaway{font-size:14.5px;font-weight:600;color:var(--blue-dk);
  border-bottom:none;padding-bottom:0;margin-bottom:10px}
```

Use it on slides that make a point, above all on one-per-paper review slides where the label names the topic and the takeaway states what the paper actually showed. A slide whose title is already self-explanatory, such as a plain matrix or a table of contents, does not need one.

## Filling the canvas

Aim for the body content to occupy roughly **85%** of the available height. The QA
script flags anything under 70%, which is the hard floor, not the target. When a
slide comes in short, enlarge the diagram, add a supporting stat strip or a closing
band, or pull content up from the following slide. When it comes in over, split it.

## Storytelling layout

The house pattern for an argument that moves: a row of column groups, each headed by a section
pill, with a filled chevron between them carrying the reader left to right.

```html
<div class="flow grow">
  <div class="fgroup">
    <div class="spill">First Beat</div>
    <div class="stack g">
      <div class="card"><p class="small">...</p></div>
      <div class="card"><p class="small">...</p></div>
    </div>
  </div>
  <div class="chev"><svg width="22" height="28" viewBox="0 0 22 28">
    <polygon points="0,0 11,0 22,14 11,28 0,28 11,14" fill="#072AC8"/></svg></div>
  <div class="fgroup">...</div>
</div>
```

Two or three beats per row. Four is too many at 1280px. Add `grow` to the flow when the row
should absorb the slide's leftover height, which stretches the cards instead of leaving the
nav floating under a gap.

A **citation pill** sits above the body when the slide rests on published sources: a full-round
blue pill, white 12.8px semibold, authors and venue only. It replaces a footnote and keeps
provenance visible where the claim is made.

## Cards

Four sanctioned variants. Rotate between them within a deck.

```css
/* 1. soft shadow, offset right and down */
.card-shadow{background:#fff;border-radius:12px;padding:13px 15px;
  box-shadow:4px 5px 14px rgba(10,40,120,.12);border:1px solid #E8F0F8}

/* 2. dotted or dashed border, for asides and caveats */
.card-dash{background:#fff;border:1.5px dashed var(--line);
  border-radius:12px;padding:12px 14px}

/* 3. solid header bar on top; .acc turns the bar orange for a proposal */
.card-head{border:1px solid var(--line);border-radius:12px;overflow:hidden;
  display:flex;flex-direction:column}
.card-head > .bar{background:var(--blue);color:#fff;font-weight:600;
  font-size:12.8px;padding:8px 14px;text-align:center;flex:none}
.card-head > .in{padding:12px 15px;flex:1;display:flex;
  flex-direction:column;justify-content:center}

/* 4. plain hairline */
.card{background:#fff;border:1.5px solid var(--line);
  border-radius:12px;padding:13px 15px}
```

All four are flex columns with `justify-content:center`, so content sits **vertically centred**
whenever a grid row or a `.stack.g` stretches the card. Text top-aligned in a tall card looks
unfinished.

**Wrap every card's content in a block element**, `<p>`, `<ul>` or `<div>`. Bare text dropped
straight into a flex card becomes an anonymous flex item that mis-measures its own width, and
the card silently grows about three times taller than it should. This is the single most
expensive defect in this stylesheet; see `mistakes.md`.

**Forbidden:** a card whose only decoration is a thick coloured left or top border wrapping a
bullet list. That is the pattern that reads as AI output.

## As is and to be

When a deck exists to propose a change to something that already exists, show both sides rather
than only the revision. Two `card-head` cards side by side: the left one plain blue quoting the
original **verbatim**, the right one `.acc` (orange bar) carrying the proposal. The reader sees
instantly which half is the author's and which was inherited, which matters when the deck goes
to the person who wrote the original.

Where the revision needs a reason, it goes in a takeaway line under the pair, not inside the
cards.

## Text alignment

Body copy is justified. Card content is vertically centred. Headings, captions, bands, stats
and table headers stay left or centre as their own rules dictate; `.ctr` forces centre where a
figure or a number needs it.

## Highlighting

Pick the weight that matches how much the point matters.

```css
/* filled band: the one sentence that must land */
.band{background:var(--blue);color:#fff;border-radius:8px;
  padding:14px 20px;font-size:16px;text-align:center}

/* tinted band: supporting emphasis */
.band-soft{background:var(--blue-lt);color:var(--blue-dk);
  border-radius:8px;padding:14px 20px}

/* pill: identifiers, field names, config values */
.pill{background:var(--blue-lt);color:var(--blue-dk);border-radius:5px;
  padding:2px 8px;font:600 12.5px 'JetBrains Mono',monospace}

/* numbered step marker */
.num{width:26px;height:26px;border-radius:50%;background:var(--blue);
  color:#fff;display:inline-flex;align-items:center;
  justify-content:center;font-weight:700;font-size:14px;flex:none}
```

## Quantitative numbers

A result deserves the number treatment, not a sentence. Set the figure enormous, put the qualifier small beside or under it, and attribute the source in small print.

```html
<div class="stat">
  <div class="fig">79,5%</div>
  <div class="qual">of 1,000 PubMed studies contain <b>at least one acronym</b></div>
  <div class="src">Source: Jin et al., 2019</div>
</div>
```

```css
.stat .fig{font-size:64px;font-weight:700;color:var(--blue-dk);
  line-height:1;letter-spacing:-2px}
.stat .qual{font-size:15px;margin-top:8px;max-width:40ch}
.stat .src{font-size:11.5px;color:var(--gray);margin-top:6px}
```

Variants that work: the figure inside a tinted `--blue-lt` panel; three figures in a row as a stat strip, each with a small circled icon above it; the figure paired with a source citation box in grey.

## Tables

Blue header row, white text. Alternating `--blue-xlt` body rows. Hairline `--line` row separators, none on the last row. 13.5px body text, 13px header. Tables beat bullet lists for any comparison with more than two attributes.

## Code

Dark panel, `#111A26` background, 9px radius, JetBrains Mono at 12-12.5px, line-height 1.55-1.6. Token colours: keyword `#7FB2F0`, string `#9CD8A0`, function `#E8C46A`, comment `#6C7C8C` italic. Keep a block under ~18 lines; a deck is not a code review.

## Assets

All images live in an `img/` folder beside the HTML and are referenced as `img/<name>.<ext>`. Logos, brand marks, and paper figures are never drawn: ask the user to drop the file into `img/`, or source the real one. See the Images section in SKILL.md.

## Citing

Small `source : link` text at the lower right of the element being cited, 11.5px, muted. For a paper figure, put the author and year directly under the embedded image.

## Cover

Title and author, and nothing else. A vertical orange-to-blue bar down the left edge, the logo
top right, the italic title, a short orange dash, one subtitle line, then the author block with
an optional round photo.

Resist adding a document-type line, a date, a course code, or a purpose statement. They are
almost never read and they crowd the one thing the cover exists to say. If the context genuinely
needs stating, it belongs in the message the deck is attached to.

## Sections and dividers

The bottom nav is the primary section mechanism and is enough on its own for a deck under ~15 slides. For longer decks, add a full-bleed divider slide at each major transition: large italic title, one-line subtitle, no nav, no page number.

Section names should be short noun phrases the audience can hold in their head. Four to six sections is the usable range.

## Language

Match the user's language. For Indonesian decks, keep English technical terms in italics, which is the academic convention the reference deck follows. Keep sentences short enough to be read at a glance from the back of a room.
