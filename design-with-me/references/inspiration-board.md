# Inspiration board

Use this at the start of a design, before drawing any screens. The goal is to learn what the person likes by letting them react to real, finished work. Most people find it hard to describe a style and easy to say "number 6, but cleaner".

This is stage 2 of [the design process](../SKILL.md). It ends at a checkpoint: send the board, then wait for the creator to pick before designing anything.

**Output:** one page of numbered previews, grouped by style, each linking to the live site. The person replies with numbers.

## When to use it

- A new design has no agreed style yet.
- The person says the current design is too basic, too plain, or "not it".
- They use a style word that can mean many things, such as minimal, sleek, or bold.

Skip it when they have already chosen a style or given you a design system.

## Steps

### 1. Write down what you know

Note these in a few lines before you search:

- What is being designed, and who will look at it.
- What the person already likes, including things outside design such as games, comics, or films.
- What they have rejected, in their own words.
- What the content is. A style has to suit the material it will hold.

Ask a question only if the answer would change what you search for.

### 2. Search wide

Collect 25 to 40 candidates, then keep 15 to 20.

- Look for finished sites of the same kind (portfolios for a portfolio), plus a few from other fields.
- Try design galleries such as Awwwards, Godly, and SiteInspire. Also search for the person's own references, for example "[favorite game] portfolio website".
- Cover at least three clearly different directions. Twenty versions of one look teach you nothing.
- Read style words loosely. "Minimalist and sleek" may mean one strong idea with little clutter, not plain text on white. Include a range from quiet to loud.

### 3. Check every site

- Open it. Drop it if it is dead, parked, or no longer matches its gallery picture.
- Look at it before you describe it. Never write a description from its title or a search result.
- Note what it does well in one sentence.

### 4. Capture previews

- Take the opening screen at desktop size, around 1440 by 900, after any intro animation ends.
- If the opening screen says little, capture the part that made you choose the site.
- If the site cannot be captured, use its gallery picture. If there is none, list it as a link under "No preview yet".
- Save pictures about 1000 pixels wide in a compressed format such as WebP, so the page loads quickly.

### 5. Build the board

- **Number every item, and never renumber.** If you add more later, continue the count. The number is how the person will answer.
- Group items into 3 or 4 styles with plain names, such as "Game menu, manga and comic" or "Sleek, with big type".
- Show each item as a large preview, its number and name, and one sentence. The whole item links to the site.
- Use one picture shape throughout, in two or three columns, and one column on phones.
- Keep the page itself neutral: white background, one typeface, no decoration. The previews should be the only loud thing on it.

A good sentence names something the person can point at:

| Weak | Better |
| --- | --- |
| A stunning, immersive portfolio. | One red, one heavy typeface, and wavy lines. |
| Great user experience. | A CV told as manga chapters, with a switch for recruiters. |

### 6. Check the board

- All pictures load and every link opens.
- Nothing is cut off on a desktop or a phone.
- Each sentence matches its picture.

### 7. Send it with an opinion

Give the link, then your top three picks, with one reason each that relates to this project. Mention anything to avoid copying. Then ask one question: which numbers do they like, and what do they like about each?

### 8. Turn the answer into a direction

Sort their picks by what they liked:

| Part | Example |
| --- | --- |
| Layout | Huge name on one side, short menu on the other (1) |
| Type | One very heavy typeface (9) |
| Color | A single strong color with black and white (9) |
| Interaction | Switch between a story view and a quick view (6) |
| Mood | Feels like a game menu, but calm (1, 5) |

Write the direction in two or three sentences, and list what to avoid. Confirm it with the person, then start designing.

If nothing lands, ask which one is closest and what is wrong with it. Search again from that answer instead of sending more of the same.

## Rules

- Borrow ideas such as layout, rhythm, and interaction. Do not copy another site's artwork, characters, logos, or text.
- Several sites may share one source, such as fan sites that use the same game art. Say so, because copying it would make the design look like all the others.
- Credit each site by name and link to it.
- Record the picks and the rejections where later sessions can find them.

## Page template

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Inspiration board</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 16px/1.5 system-ui, sans-serif; background: #fff; color: #111; padding: 28px clamp(16px, 3vw, 44px) 60px; }
  h1 { font-size: clamp(32px, 4vw, 52px); line-height: 1.05; }
  h2 { font-size: 26px; margin: 44px 0 16px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 400px), 1fr)); gap: 30px 20px; }
  a { color: inherit; text-decoration: none; }
  img { display: block; width: 100%; aspect-ratio: 8 / 5; object-fit: cover; background: #ddd; }
  h3 { font-size: 19px; margin-top: 10px; }
  a:hover h3, a:focus-visible h3 { text-decoration: underline; }
</style>
</head>
<body>
  <h1>Inspiration board</h1>
  <p>Pick by number. Click a picture to open the site.</p>

  <section>
    <h2>Style group name</h2>
    <div class="grid">
      <a href="https://example.com">
        <img src="pics/1.webp" alt="Site name, opening screen" loading="lazy">
        <h3>1 Site name</h3>
        <p>One sentence on what to notice.</p>
      </a>
    </div>
  </section>

  <section>
    <h2>No preview yet</h2>
    <p><a href="https://example.com">2 Site name</a></p>
  </section>
</body>
</html>
```
