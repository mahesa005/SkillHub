---
name: slide-notes-artifact
description: Use when the user wants lecture slides turned into a study note they can mark up on the page, with highlighter, pen, text boxes, undo and export, plus diagrams for the hard parts. Builds on slide-to-paper-explainer.
---

# Slide notes artifact

Turn a slide deck into a paper-style study note, published as one interactive page. The reader can highlight, erase, undo, draw, add text boxes and export a copy that keeps all their marks. The writing rules come from `slide-to-paper-explainer`. This skill covers the page and the habits that keep the reader's marks safe.

## When to use

- The user attaches slides and asks for notes they can highlight, annotate or study from.
- The user says they will mark the parts they do not understand, or asks for "an artifact I can use a highlighter on".
- A follow-up deck arrives for the same course: use the same page style, with a different storage prefix.

If the user only wants an explanation to read once, answer in the chat and skip the page.

## Workflow

1. **Read the deck properly.** Extract the text, then render the pages that hold pictures and look at them (contact sheets of 4 pages at about 70 dpi work). Slide text alone loses diagrams, tables and figures.
2. **Check the numbers.** Re-compute every worked example and formula in the slides with a short script. Note anything that does not add up. Do not silently fix it.
3. **Write the article fragment** (see "Article conventions") following `slide-to-paper-explainer`: definitions first, one analogy kept all the way through, worked examples, slide numbers in `(p.N)`, anything not from the slides marked as added, and a short summary at the end. Write in the user's language and keep technical terms in English.
4. **Add figures** for anything that is a process, a flow, a state, or a comparison (see `references/figures.md`). The user's own highlights tell you which parts need them: dense paragraphs they cannot follow should become a figure plus short text.
5. **Build the page** with the script, then smoke-test it if a headless browser is available:

   ```
   python scripts/build_note.py --content article.html --title "Title" \
       --description "Two to four plain sentences on what the page is and what you do in it" \
       --prefix course-topic --out index.html
   ```

   `--prefix` is the browser-storage name. Use a new prefix for each note so two notes never share marks.
6. **Publish** `index.html` as a hand-built artifact page (no ready-made artifact type has a highlighter). Give the page a title and the `claude:search` description, which the script already fills in.
7. **Reply briefly:** what the page is, what it can do, any slide pages you could only read at low resolution, and anything you could not verify. Do not repeat the link if the app already shows it.

## Article conventions

The fragment goes inside `<article id="art">`. Use only these elements and classes, because the template styles them:

| Use | For |
|---|---|
| `h1`, `.by` | Title and the one-line source note |
| `h2`, `h3` | Sections. Number the `h2` |
| `p`, `ul`, `ol`, `table` | Prose first. Lists and tables only for scanning or comparing |
| `.pg` | Slide reference, e.g. `<span class="pg">(p.12)</span>` |
| `.added` | Marks content that is not from the slides |
| `.box` | The analogy, or a short callout |
| `.eq` | Formulas, matrices and small worked calculations (monospace, no wrapping) |
| `figure.fig` with inline `svg` | Diagrams, with a `figcaption` |

No `<script>`, no external images, no `{{`. The build script refuses them.

## Keep the reader's marks safe (important)

Highlights are saved in the reader's browser as character offsets into the article text. Pen strokes and text boxes are saved as pixel positions on the page.

- **After the page is published, do not change the article text.** Inserting or deleting any text shifts every highlight below it. Answer follow-up questions in the chat instead, and say you left the page alone for that reason.
- If new content really must go in, either publish it as a separate copy, or add a one-time migration in the script that shifts stored offsets at and after the insertion point (and set a version key so it runs once). Say what you did.
- Edits to the toolbar, CSS or script do not move highlights. Keep the same storage key names when you do edit them.
- Do not reorder, rename or remove ids the script uses: `art`, `bar`, `mode`, `tools`, `undo`, `show`, `exp`, `panel`, `list`, `copy`, `copybox`, `clear`, `close`, `addtext`, `drawmode`, `opts`, `sz`.

## What the page can do

- Highlight in four colors, erase, undo (Ctrl or Cmd + Z), and a panel that lists every highlight, jumps to it, and copies them all as text.
- Pen drawing and floating text boxes, with color and size.
- **Export:** copies a standalone HTML copy to the clipboard. The copy still highlights, erases, undoes and draws, and starts with the reader's current marks. The reader pastes it into a text editor, saves it as `.html`, opens it in a browser, and can print it to PDF. The copy keeps its own storage key, so it does not collide with other exports. Marks made inside the copy stay in that browser and do not sync back.
- Limits to tell the user: storage is per browser and per device; the sandbox blocks downloads and printing from inside the artifact, which is why export goes through the clipboard; drawings and text boxes may shift if the window width differs a lot from where they were made.

## Writing style for the user's notes

- Short paragraphs. Split any block that mixes a definition, a formula and an example.
- One figure per concept that has steps or parts, placed next to its definition.
- A student's study note, not a polished report: plain headings, no slogans, no filler.
- Be direct when a slide is unclear or wrong, and mark your own readings of small or low-resolution text.
- If the user writes casually in a mix of Indonesian and English, answer in the same register, and keep the note itself in the language they asked for.

## Testing the page

After building, a quick headless-browser check is worth doing when Playwright is available: load the page, select text and dispatch `mouseup` on `document`, check `mark.hl` appears and `Undo` works, switch on Draw and drag, add a text box, click Export, read the clipboard, load the copy in a fresh browser context and check the marks, stroke and text box are back. The console must stay free of errors.
