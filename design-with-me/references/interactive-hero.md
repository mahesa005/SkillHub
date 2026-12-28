# Recipe: an opening screen that reacts to the visitor

Build notes for an opening screen with four parts: a grid that rises and lights up around the cursor, a very large name, key words in their own fonts, and pictures that drop in when a word is clicked. It suits a page that should make people curious.

**Do not reuse it as it is.** The night city look came from one creator's feeling. Keep the behavior and change what it stands for. See "Make it your own" below.

## What makes it work

1. **It starts quiet.** The grid is almost dark, with one soft light moving on its own, so there is something to discover.
2. **It answers the visitor.** Blocks rise near the cursor within a fraction of a second and sink more slowly.
3. **It remembers.** Lights stay on where the cursor has been and fade over about 20 seconds. This is what makes people keep exploring.
4. **The words stay readable.** The scene fades out behind the text.
5. **The second surprise waits for a click.** Pictures never fall while the visitor is only exploring the grid.

## The grid

Draw it with WebGL2: one box, drawn about 3,000 times in a single call (instancing). No library is needed.

- **Grid:** 64 by 46 boxes, seen from above at an angle of about 35 degrees, with fog that hides the far edge.
- **Per box:** position, one random number, `heat` (how far it has risen) and `lit` (how many windows are on).
- **Height:** `0.12 + random * 0.34 + heat * (0.7 + random² * 3.6)`. Squaring the random number gives many low boxes and a few towers.
- **Windows:** divide each side into small cells in the fragment shader. Give every cell a random threshold, and turn it on when `lit` passes it, so windows come on one by one.
- **Cursor:** cast a ray from the cursor to the ground to find the point it is over, then ease the light toward that point.

Each frame, for every box:

```js
const near = Math.exp(-distanceSquared * 0.075) * glow;            // 1 under the cursor, 0 far away
const speed = near > heat[i] ? riseSpeed : sinkSpeed;               // 1 - exp(-dt * 7), or 1 - exp(-dt * 2.1)
heat[i] += (near - heat[i]) * speed;
lit[i] = Math.max(heat[i], lit[i] * Math.exp(-dt * 0.055), 0.05);   // the memory
```

- **Idle:** after 2.6 seconds without movement, let the light wander slowly. This also gives phones some life.
- **Click:** send a ring outward from the point that was clicked, and raise the boxes as it passes.
- **Text:** fade the canvas with a CSS mask, from full strength near the middle to about 13% behind the words.

## Type

- One main font with some character, for almost everything. The example uses Bricolage Grotesque.
- The name runs nearly the full width on desktop (about 10% of the screen width) and stacks on phones.
- Two or three key words get their own font, chosen for meaning: a soft italic (Fraunces), playful lettering (Bangers), and a neon-sign script (Yellowtail).
- Fonts differ in size at the same setting, so scale each one by eye. The example uses 1.13, 1.16, and 1.26 times the text size.
- Give the key words the accent color and a dotted underline, so people can tell they can be clicked.
- Keep a word and the punctuation after it in one `white-space: nowrap` span, or the full stop can end up alone on the next line.

## Pictures that drop in

- Make each key word a real `<button>`, and mark it with `aria-expanded`.
- Drop three or four pictures for each word, 120 milliseconds apart. Three are enough on phones.
- Let each one fall for about 0.6 seconds, dip slightly past its place, bounce once, and settle at a small angle.
- Clear them after 7 seconds, on a second click, or with Escape. Only one set shows at a time.
- Place them over the empty part of the scene, never over the text.
- Use the creator's own photos where possible. Draw original stand-ins until then, and do not use characters or logos that belong to someone else.

## Sound

- Create the audio only after the visitor turns it on. Browsers block it before that, and many people open links at work.
- Keep it low: a soft room hum, a quiet note when the light moves to a new block, and a small thud when a picture lands.
- Pick notes from a pentatonic scale, so any order sounds fine.
- Claude cannot hear the result, so ask the creator to judge it.

## Make sure it works for everyone

- **Less motion:** when the device asks for reduced motion, draw one finished still view with some lights on, and fade the pictures in. Add a visible Motion switch too.
- **No WebGL:** show a warm still background instead. The page must make sense without the grid.
- **Battery:** stop drawing when the tab is hidden or the section is off screen, and limit the drawing resolution to about 1.6 times the screen size.
- **Phones:** react to touch, and never block scrolling.
- **Check:** desktop, phone, every language, motion off, keyboard only, and the browser console for errors.

## Make it your own

Start from the creator's scene and ask what lights up, rises, or wakes when someone comes near.

| Feeling | What the grid could become |
| --- | --- |
| Cozy night, curious | City blocks with windows that light up |
| Calm, open | Tall grass that leans away from the cursor |
| Precise, confident | Thin metal pins that rise like a relief |
| Playful | Keys or tiles that pop up and play notes |

Change the shape, the light, the color, and the fonts together. If only the color changes, it will look like a copy.
