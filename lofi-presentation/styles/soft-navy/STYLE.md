# Soft navy

A finished design for decks made with the lo-fi skill: flat, minimal, and light, with more definition than lo-fi. This file works on its own. The script only saves time.

**What stays the same as lo-fi:** the font (Calibri), type sizes, text, positions, white background, and progress bar, including its original navy (14305E).

Rules without a tag come from the owner of this style. **[suggestion]** marks a choice that extends those rules to a case the owner has not reviewed.

## Color

| Role | Code |
|---|---|
| Navy: titles, headings, numbers, schedule bars, chart series | 2C4468 |
| Soft navy: borders of ordinary cards | 456490 |
| Blue: small labels, second series | 3F6698 |
| Orange: text, then borders | A65A26, B06A30 |
| Purple: text, then borders (another party) | 665686, 7F6EA3 |
| Text | 1A1A1A |
| Pale fills: blue, orange, purple | EBF0F7, FBF0E4, F1EDF7 |
| Container border | C5CEDB |
| Line beside a heading | 9FB0C8 |

No gradients, shadows, or dark blocks with white text. Bars in charts and schedules are solid navy.

## Section headings

A heading has no line under it, but it is not left bare either. A thin line (1 pt) runs beside it, from 0.12 inch after the last letter to the right edge of its section, at the middle of the text. It ties the heading to the content below.

- Apply it to every heading at the same level, including headings drawn inside a diagram.
- A heading inside a container needs no line. The container already holds it.
- Smaller headings under a section heading stay plain.

## Boxes

| Kind | Fill | Border |
|---|---|---|
| Key point, and a square box that must stand out | white | navy, 80% opacity, 1.25 to 1.6 pt, square corners |
| Ordinary card or file | white | soft navy, 1 pt |
| Card that explains something | pale blue, orange, or purple | same color family, 1 pt, small rounded corners |
| Table, or text arranged like a table | white | container border, 0.75 pt, rounded corners of 0.08 inch |
| Several small cards of equal weight | none | one shared box, divided by thin lines |

- **A pale fill always has a border.** A fill without one looks unfinished.
- **A colored table column is flush with its container.** It reaches the top, right, and bottom edges and follows the rounded corners, so it never looks cut off.
- **A group of small cards becomes one box with dividers.** When the group matters, such as the scope of a project, use a soft navy border of 1.25 pt and dividers in 8FA3C0 at 1 pt. Otherwise use the container border.
- **Containers extend 0.08 inch** past the text on the left and right, so the text itself does not move.
- Mix square and rounded corners by role, as in the table above. All-rounded slides lose their firmness.

## Diagrams

Recolor the SVG source, then render it again at double size. Nodes get a paler fill and a firmer outline: E4EBF4 with 456490, FBF0E4 with B06A30, E6DFF0 with 7F6EA3, and E9F1EA with 5B8A6F. Boxes in a diagram are not dark.

## What has been rejected

| What was made | What replaced it |
|---|---|
| Dark navy blocks with white text | white boxes with a navy border |
| Gradients, gloss, and shadows | flat color |
| A different font | the lo-fi font |
| A redesigned progress bar | the lo-fi progress bar |
| Pale blue behind almost everything | white, with pale fills only on cards that explain |
| Removing nearly every fill | a few pale fills, so the slide does not feel empty |
| A line under every section heading | a thin line beside it |
| Headings with nothing around them | the same thin line, or a container |
| Pale cards without a border | the same cards with a 1 pt border |
| A colored column that stops short of its box | a column that is flush with the box |
| Full-strength navy borders | the same borders at 80% opacity |

## Applying it

```bash
python3 styles/soft-navy/apply_style.py lofi.pptx styled.pptx --spec spec.json --diagrams diagrams/
```

The script needs python-pptx and Pillow, plus Chrome or Chromium for `--diagrams`. It recognizes the colors and shapes that the lo-fi skill uses. It handles colors, headings, tables, key points, ordinary cards, and bars by itself.

Four choices depend on the content, so you make them in the spec: text that needs a container, small cards to merge, colored columns, and cards that explain. The format is at the top of the script, and [example-spec.json](example-spec.json) is a working one. To find shape numbers, list `shape.shape_id` with python-pptx.

Then check:

- [ ] Every slide has been rendered and looked at
- [ ] The text, type sizes, and positions match the lo-fi deck
- [ ] No heading is bare, and no line touches its heading
- [ ] No pale fill is missing its border
- [ ] Colored columns reach the edges of their containers
- [ ] No text touches a container border

## Examples

- [example-slides.pptx](example-slides.pptx): all 25 lo-fi examples in this style, with placeholder text and the same numbers as in the main skill.
- [images/](images/): a preview of each one.

The owner approved this style on a real deck. The examples apply the same rules to every slide type. Types that were not in that deck (2, 3, 5, 8, 10, 22, and 24) are a [suggestion].
