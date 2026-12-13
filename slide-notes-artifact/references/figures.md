# Figures for study notes

Use inline SVG inside `<figure class="fig">`. The template sets `figure.fig svg{width:100%;height:auto}`, so give each SVG a `viewBox` and no fixed width.

## Rules

- Colors come from the page variables so light and dark mode both work: text `var(--fg)`, boxes `var(--card)` with stroke `var(--line)`, the highlighted box stroke `var(--accent)`, arrows `var(--muted)`. The pen colors are `var(--ydot)`, `var(--gdot)`, `var(--bdot)`, `var(--pdot)`.
- No external images, no `<script>`, no `<foreignObject>`.
- Keep text at least 13 px after scaling. A `viewBox` about 520 to 640 wide keeps 14 to 15 px text readable on a phone.
- One idea per figure. Put the figure next to the definition it explains, and add a `figcaption` that says what to look at.
- Add `role="img"` and an `aria-label` that says what the picture shows.
- The text of an SVG counts as article text for highlight offsets, so write the figure once, before publishing.

## Good candidates

- A pipeline (understand, decide, respond; index, retrieve, rerank, generate).
- A state that changes over time: two columns before and after, or one row per step with the changed value marked.
- A comparison of two designs side by side.
- A worked example drawn as a small grid or matrix, with the changed cell colored.

## Flow example

```html
<figure class="fig">
<svg viewBox="0 0 520 90" role="img" aria-label="Three steps: understand, decide, respond">
  <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--muted)"/></marker></defs>
  <g font-family="system-ui,sans-serif" font-size="15" text-anchor="middle">
    <rect x="10" y="20" width="130" height="50" rx="8" fill="var(--card)" stroke="var(--line)"/><text x="75" y="50" fill="var(--fg)">Understand</text>
    <rect x="195" y="20" width="130" height="50" rx="8" fill="var(--card)" stroke="var(--line)"/><text x="260" y="50" fill="var(--fg)">Decide</text>
    <rect x="380" y="20" width="130" height="50" rx="8" fill="var(--card)" stroke="var(--accent)"/><text x="445" y="50" fill="var(--fg)">Respond</text>
    <path d="M140 45H193" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ar)"/>
    <path d="M325 45H378" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#ar)"/>
  </g>
</svg>
<figcaption>Figure 1. What to look at.</figcaption>
</figure>
```

If a note has several figures, give each arrow marker a different id (`ar1`, `ar2`, ...), because ids are shared across the whole page.

## Check

Render the page, screenshot it at about 1000 px wide and again at about 400 px wide, and look at every figure. Fix overlapping labels before publishing.
