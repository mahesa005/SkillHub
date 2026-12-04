# Mistakes

Every entry below was an actual defect shipped in a draft and caught by the user or by a verification sweep. Check against this list before calling a deck done.

## Diagrams

**Unbundled fan-in.** Four connectors each drawn as its own path into one target box, entering at four slightly different points. Result: visible stubs, several arrowheads crowding one edge, an obviously messy junction. Fix: the merge bus in `diagrams.md`. This was the single most-reported complaint.

**A line routed through a box.** A connector ran vertically straight through an unrelated node, slicing its subtitle text in half. It was invisible in a thumbnail and obvious at full size. Fix: route down the clear channel between boxes; if there is none, move a box.

**A label sitting on its own connector.** A link label was placed at a coordinate the diagonal line passes through, so the stroke cut through the text. Fix: compute the line's y at the label's x-range and place the text clear.

**viewBox aspect mismatch.** An overlay SVG had `viewBox="0 0 1168 400"` inside a 1168x428 container with `preserveAspectRatio="none"`. Everything stretched 7% vertically, so connectors that were supposed to point at specific table rows drifted up to 20px off near the bottom. Nothing looked broken; it was simply wrong. Fix: match the viewBox to the container's real pixel size.

**SVG text clipped at the slide edge.** A bar chart's longest label extended past the viewBox and was cut off by the slide boundary. Fix: rescale the bars to leave label room, and verify every text node is inside the viewBox.

## Assets

**Inventing a brand logo.** A company logo was approximated as hand-drawn SVG paths because the real file had not been asked for. The user supplied the actual PNG afterwards and it had to be redone. **Never draw a logo.** Ask the user to put the real file in `img/`, or source it yourself into `img/`.

**Referencing a paper figure from memory.** Describing or redrawing a figure from a paper instead of embedding the real one. Download or screenshot the figure into the project and embed it.

**Embedding a real figure and then shrinking it to nothing.** Figures capped near 85-120px tall so a slide would fit. The reader cannot read the axis labels or the box text, so the figure becomes decoration and the effort of sourcing it is wasted. Give a figure 170px or more, and if the slide will not take it, split the slide rather than shrink the figure.

**Repeating the logo on every slide.** A logo card in the corner of all thirteen slides. It is noise after the first look and it crowds the header. The logo belongs on the cover only.

## Layout

**Bare text inside a flex card, the anonymous flex item trap.** The cards in this stylesheet are
flex columns so their content can sit vertically centred. Text written straight into a card, with
no `<p>` around it, becomes an *anonymous flex item*, and it mis-measures its own available width:
a card that is 106px tall as `display:block` rendered at **311px** as `display:flex`, roughly
three times too tall. Six slides overflowed at once from this single cause, and the symptom looks
nothing like the cause. `display:grid` with `align-content:center` fails identically. The fix is
not to abandon centring, it is to wrap: every card's content goes inside `<p>`, `<ul>` or `<div>`.
Diagnose it by toggling the card to `display:block` and comparing heights; if the block height is
sane and the flex height is not, an anonymous item is the culprit.

**Content overflowing the slide.** Body content taller than the fixed slide height, so it either clipped or pushed the nav bar off. Fix: measure `scrollHeight` against `clientHeight` for every slide body, then shrink type, tighten padding, or split the slide. Splitting is usually the right answer.

**Large dead space at the bottom.** Several slides ended around 65% of the height with the nav floating alone below. It reads as unfinished. Fix: enlarge the diagram, rebalance columns, or pull content up from the next slide.

**Transform-related false positives.** `getBBox()` on a rotated text node reports the pre-transform box and can look like an overflow when the rendered element is fine. Confirm with `getBoundingClientRect()` before "fixing" it.

## Text

**Em dashes and emoji after being told not to use them.** They crept in through `&mdash;` entities. Fix: grep for both the entity and the literal `—` before delivering.

**Too much text.** The first instinct is to write a paragraph where a phrase works. The presenter says the sentence; the slide shows the phrase.

**Narrative headlines.** Every header title was written as a claim sentence: "Skor benchmark umum tidak bisa memprediksi performa di domain baru", "RAG modern bukan satu langkah, melainkan empat tahap". The user asked twice for non-descriptive titles and it was misread both times, because "context-based" was taken to mean "state the point" when it meant "name the place". Titles are 2-5 word labels: `Hybrid Retrieval`, `Latar Belakang`, `Matriks Gap`. The claim moves to the takeaway line under the rule. Fix: read the "Headlines" section in `SKILL.md` before writing any title, then list the titles alone and check they read as a table of contents.

**Unprompted hedging in front of a reviewer.** A deck for a thesis supervisor opened its closing slide with "disusun sebagai bahan diskusi, bukan sebagai keputusan" and carried a caveat box listing the work's own weaknesses. Neither was asked for, and both undercut work that was sound. State findings plainly and let the label ("Arah Sementara", "Draf") carry the provisional status. Caveats the author needs to track belong in the working notes, not on the slide. Name such a column "Langkah berikutnya" rather than "Catatan" so open items read as planned work.

## Cards

**The slop pattern.** A card with a thick coloured left border wrapping a bullet list, repeated identically down the slide. It is the single most recognisable AI-deck tell. Use shadow, dotted, header-bar, or hairline cards, and vary them.

## PDF export

**A blurred box-shadow turning into a grey slab in the PDF.** The deck looked correct in the
browser and wrong in the exported PDF: a hard-edged grey rectangle sat behind each shadow card,
extending past it on every side. Chromium's print-to-PDF **does not render shadow blur**. It paints
the entire blur radius as one flat filled rectangle, so `box-shadow:4px 5px 14px rgba(10,40,120,.12)`
exported as a solid block roughly 12-19px larger than the card on all four sides. Inspecting the
PDF's vector objects confirmed it: a fill of exactly `rgb(10,40,120)` at a rect larger than the
card. The fix is a print override that swaps the blur for a zero-blur offset, which exports
faithfully: `@media print{ .card-shadow{box-shadow:3px 4px 0 #E4EBF6} }`. Every blurred shadow
that survives into print needs its own override, so check with `grep -n "box-shadow"` before
exporting.

## Process

**Producing a PDF before the deck was confirmed done.** The PDF is a separate step the user opts into after the HTML is approved. Offer, do not assume.

**Choosing a visualization without asking.** The user has opinions about whether a concept should be a diagram, a table, or a number. Guessing wastes a build cycle. Ask with options.

**Batching fixes without re-verifying.** Each round of edits can introduce a new overflow. Re-run the QA sweep after every batch, not once at the end.
