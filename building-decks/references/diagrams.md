# Diagrams

Diagrams are hand-authored inline SVG with coordinates you compute deliberately. Never hand a diagram to a chart library and hope. Never draw one freehand and hope the arrows land.

Set a `viewBox` and lay out on a grid you decide first: box x positions, box widths, row centre-lines. Write the numbers down, then place every element against them. Most diagram defects are arithmetic, not aesthetics.

## The merge bus: the single most important rule

When several sources feed one target, or one source feeds several targets, **do not draw one path per connection into the shared end**. That produces stubs at slightly different entry points, several arrowheads crowding one edge, and lines that look hand-shaken.

Draw a bus instead:

1. A short horizontal stub from each source, all ending at the same `x`.
2. One vertical trunk at that `x`, spanning from the topmost to the bottommost stub.
3. **One** arrow from the trunk into the target, on the target's centre-line.
4. A small filled dot at the junction where the trunk meets that arrow, so the merge reads as deliberate.

```xml
<!-- four sources merging into one target at (260, 198) -->
<g fill="none" stroke="#2E7BD6" stroke-width="1.6">
  <path d="M166 66 H218"/><path d="M166 148 H218"/>
  <path d="M166 230 H218"/><path d="M166 312 H218"/>
  <path d="M218 66 V312"/>
  <path d="M218 198 H260" marker-end="url(#arrow)"/>
</g>
<circle cx="218" cy="198" r="3.2" fill="#2E7BD6"/>
```

Fan-out is the mirror image: one stub out of the source, one vertical trunk, then one arrow per target, each with its own arrowhead.

## Routing

- **Orthogonal only** for flow, architecture, and pipeline diagrams. Use `H` and `V` path commands, never `L` with two changing coordinates. Diagonals are for star schemas and org charts, where the radial shape is the point.
- **A connector must never cross a box it does not connect to.** Before routing, list the occupied x-ranges and y-ranges. Find the clear channel between boxes and run the line down it. If there is no clear channel, the layout is wrong: move a box.
- Stop an arrow 4-6px short of its target's edge. The arrowhead should touch, not overlap.
- Give every arrowhead the same marker. Mixing sizes looks accidental.
- Dashed grey is for secondary, optional, or "skipped" relationships. Solid blue is the main path.

## Labels on connectors

A label must not sit on top of its own line. Compute where the line is at the label's x-range and place the text clear of it, then verify. Labels sit above a horizontal line or beside a vertical one, never centred on the stroke.

## System architecture diagrams

The preferred style, matching the user's reference figures:

- **Dashed rounded containers** group each stage of the pipeline.
- Each container carries a **solid black tab at its top-left** with white bold text naming the stage. This tab is what makes the style recognisable.
- Inside a container, white cards with thin borders hold the real artefacts: screenshots, model outputs, brand logos.
- **Left to right** overall flow, with orthogonal black connectors between containers.
- A feedback or retry edge runs back underneath the main row, labelled with its condition, for example `Conditional Edge (Verification Failed)`.
- Technical identifiers stay in monospace.
- Caption underneath: `Figure N: <description>`, or `Gambar N:` in Indonesian.

Brand logos inside these containers must be real files. See the images rule in SKILL.md.

## Charts

- Bars, lines, and stat strips are drawn as SVG using the same palette, not imported from a chart library.
- Label bars to the **right of the bar end**, and check the longest label still fits inside the viewBox. Long labels clipping at the slide edge is a recurring defect.
- If proportions force a bar too wide for its label, rescale all bars to a smaller maximum and keep the ratios. Never let one bar dictate a clipped label.
- Axis lines and gridlines in `--line`. No 3D, no gradients, no shadows on data marks.

## viewBox discipline

- The `viewBox` aspect ratio should match the rendered box. When it does not and `preserveAspectRatio="none"` is set, everything scales unevenly and connectors drift off the rows they point at. This is subtle and it will not look wrong until someone checks a specific alignment.
- When an SVG overlays absolutely-positioned HTML, for instance connector lines between HTML table cards in an ER diagram, set the `viewBox` to the container's exact pixel size so SVG units equal CSS pixels. Then read the real row centres from the DOM and use those numbers as the path coordinates.
- Every shape and every text node must sit inside the viewBox. Verify, do not eyeball.

## Entity and schema diagrams

Build the tables as HTML for clean typography, absolutely positioned inside a `position:relative` container, with one absolutely positioned SVG behind them drawing the connectors. Read the actual rendered centre of each key row from the DOM and pin the path endpoints to those values. Put a small dot at each endpoint so the connection point is unambiguous.

## Verification

After drawing, run `assets/qa-check.js`. It flags shapes outside the viewBox and connectors crossing unrelated boxes. Background panels and group containers legitimately contain lines, so hits on large containers are expected; hits on content boxes are defects.
