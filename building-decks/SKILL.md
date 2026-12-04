---
name: building-decks
description: Use when asked to create, build, design, restyle, or continue a slide deck, presentation, pitch deck, seminar slides, thesis or sidang slides, or when a request mentions "deck", "slides", "PPT", "pptx", "presentasi", or turning notes, a paper, or a document into slides.
---

# Building Decks

## Overview

A deck is **one self-contained HTML file**, one `<section class="slide">` per slide, rendered at a fixed 16:9 size. HTML is always the deliverable. PDF is a later, separate step the user opts into.

**Core principle: one slide, one purpose.** If a slide needs two sentences to say what it is about, it is two slides.

**Second principle: the deck is a presenting aid, not a document.** The presenter speaks the detail. The slide carries only what the eye needs.

## Ask before building

Two gates. Do not skip either, even when the topic seems obvious. Use `AskUserQuestion` with concrete options.

**Gate 1, Purpose.** Ask what the deck is for, because it changes density, tone, and length. Offer options such as: live presentation with a speaker / self-reading handout / seminar or thesis defence / internal knowledge sharing / stakeholder or client pitch.

**Gate 2, Visualization.** Once the outline exists, list the concepts that could be visualized and ask which form the user wants for each. Offer real options: flow diagram, comparison table, big-number stat, layered pyramid, matrix, timeline, annotated screenshot, or plain text when a picture would add nothing. Never silently pick.

Ask both up front in one turn where possible. If the user says "just decide", pick and state what you picked.

## Workflow

1. Ask the two gates.
2. Draft the outline: slide list with one purpose line each. Show it before building if the deck is over ~10 slides.
3. Gather real assets into `img/` before building. See "Images" below.
4. Build the HTML from `assets/deck-template.html`. Copy it, do not reinvent the CSS.
5. Run the QA sweep in `assets/qa-check.js`. Fix every hit.
6. Show the user. Iterate.
7. **Only after the user confirms it is complete**, offer the PDF. Before exporting, `grep -n "box-shadow"` and make sure every blurred shadow has a zero-blur `@media print` override, or Chromium paints each one as a grey slab. Verify the export by inspecting the PDF's own objects, not only by eye.

## Non-negotiables

Every content slide has all four:

| Element | Rule |
|---|---|
| **Header title** | A short label naming where the reader is. Never a sentence. See "Headlines". Left accent tab beside it. |
| **Page number** | Top right, filled blue badge with white text. Always. |
| **Section nav** | Bottom bar listing every section, current one filled. Keeps the reader oriented. |
| **Wrapped card content** | Every card's text sits inside `<p>`, `<ul>` or `<div>`, never bare. See "Cards and highlighting". |

Cover and section dividers are exempt from the nav and page number.

The **logo appears on the cover only** and is never repeated on content slides. The **cover carries
the title and the author and nothing else**: no document-type line, no date, no purpose statement.

## Headlines

**The header title is a label, not a narrative.** It names where the reader is, the way a chapter heading does. Two to five words, a noun phrase, no verb, no claim, no punctuation at the end.

Good: `Latar Belakang` &middot; `Alur Sistem RAG` &middot; `Hybrid Retrieval` &middot; `Matriks Gap` &middot; `Arah Sementara`

Wrong, because each is a sentence making a point: `Topik ini bukan satu masalah, melainkan tiga yang harus disambung` &middot; `Skor benchmark umum tidak bisa memprediksi performa di domain baru` &middot; `RAG modern bukan satu langkah, melainkan empat tahap`

The point those sentences were making is still worth showing. It goes **on its own line directly under the title**, above the rest of the body, styled as a takeaway rather than as a heading. So the slide reads:

```
kicker      Semantic Search - ACM TOIS - 2023      (context: where this sits)
TITLE       Hybrid Retrieval                       (label: 2-5 words)
----rule----
takeaway    Bobot penggabungan sparse dan dense    (the claim, one line)
            menentukan hasil, dan harus disetel
            per domain.
body        ...
```

A useful test: if the deck's titles were listed alone as a table of contents, would they read as an outline? Labels do. Sentences do not.

For a deck of paper reviews, one slide per paper, the title is what the paper contributes (`Fondasi RAG`, `Benchmark Bahasa Indonesia`), not the paper's own title and not its finding.

## Hard rules

- **Header titles are labels, never sentences.** See "Headlines" above.
- **Never generate a logo, brand mark, or product icon yourself.** See "Images" below.
- **Never invent a figure from a paper.** See "Images" below.
- **No emoji. No em dashes.** Unless the user asks for them.
- **Defaults when unspecified:** the blue palette and Poppins from the template.
- **Do not over-engineer.** No slide is improved by more text.

## Images

**Never generate a logo, brand mark, product icon, university crest, or a figure from a paper.** Not as SVG paths, not as an approximation, not "close enough". A drawn logo is wrong even when it looks right, and it always has to be redone.

Every image the deck uses lives in an **`img/` folder** beside the HTML file, and is referenced as `img/<name>.<ext>`. Create the folder if it does not exist.

When a real asset is needed, get it in this order:

1. **Ask the user to put the file in `img/`.** Name exactly what is needed and where it goes, for example: "Put the ParagonCorp logo in `img/paragon-logo.png` and I will embed it." This is the default when the asset is a brand, a product logo, or anything the user is likely to already have.
2. **Find it yourself** if it is publicly available: download or screenshot it, save it into `img/`, then embed it.
3. **Build the slide with a placeholder** and carry on with the rest of the deck rather than stalling. Mark the gap clearly and list every outstanding file when handing back, so the user can drop them in.

Never silently substitute a drawn approximation for a missing asset, and never leave a broken `<img>` in a deck you hand over.

Practical notes:
- A transparent PNG needs a white bordered card behind it, or it disappears on a light slide.
- For a single logo repeated across every slide, embed it once as a base64 background in the stylesheet and reference a class, rather than repeating the data URI on all 30 slides.
- Attribute paper figures underneath the image with author and year.

## Cards and highlighting

The AI-slop card is a colored left border plus a bullet list. **Never produce that.**

Use instead, and vary across a deck so it does not look mechanical:
- White card with a **soft drop shadow offset right and down**
- **Dotted or dashed border** card, for asides and caveats
- Card with a **solid blue header bar** across the top, or an **orange** one for the proposal half of an as-is/to-be pair
- Plain hairline-bordered card

**Wrap the content of every card** in `<p>`, `<ul>` or `<div>`. The cards are flex columns so
their text sits vertically centred when a row stretches them; bare text becomes an anonymous flex
item, mis-measures its width, and silently makes the card about three times too tall.

Anything that matters must look different from its surroundings so the eye catches it: a filled blue callout band, a heavy bold blue term, a bordered pill, or a large stat. Quantitative results get the **big-number treatment**: the figure set very large and bold, with its unit and source small beside it.

Details and copy-paste recipes: `references/house-style.md`.

## Layout

Fill the slide. Large blank regions at the bottom mean the layout is wrong: enlarge the diagram, rebalance the columns, or move a slide's content up into it. Equally, never cram. Adjust placement and element size until the slide is pleasant, then verify nothing overflows.

## Diagrams

Diagrams are hand-authored inline SVG with computed coordinates. The single most common defect is **messy arrows**. Read `references/diagrams.md` before drawing any flow, architecture, or connector diagram. It covers the merge-bus rule for fan-in and fan-out, orthogonal routing, and the system-architecture style the user prefers.

## Before saying it is done

Run `assets/qa-check.js`. It reports content overflow, elements escaping the slide, SVG shapes outside their viewBox, and connector lines crossing boxes they do not connect. A clean report is the bar. Then read `references/mistakes.md` and confirm none of the listed failures are present.

## Red flags

- About to draw a logo as SVG paths → stop, ask the user to put the real file in `img/`
- A diagram where each connector is its own path into a shared target → stop, use a merge bus
- A card with a colored side border and a bullet list → stop, that is the slop pattern
- Bare text written straight inside a card → stop, wrap it in `<p>`
- A figure capped under about 150px tall → stop, enlarge it or split the slide
- Orange used anywhere but a proposal, a studied component, or the two brand marks → stop, make it blue
- A logo repeated on content slides, or a cover carrying more than title and author → stop, strip it
- Writing the PDF before the user confirmed the deck is finished → stop, offer first
- A slide whose bottom third is empty → stop, rebalance
