---
name: slide-to-paper-explainer
description: Use when the user attaches terse lecture slides and wants a fuller, paper-style narrative explanation for a beginner, with every term defined, worked examples, and errors flagged.
---

# Slide to paper explainer

Turn a terse slide deck (PDF or PPTX) into a flowing, paper-style explanation that a beginner can follow. The slides are the source; the output is the context the slides leave out.

## When to use

The user attaches lecture slides and says they are too short, too compressed, or hard to follow, or asks to "explain this slide deck", "jelasin slide ini", "buat kayak paper", or to give more context.

## Before writing

1. Read the whole deck, not only the extracted text. Slides that show a diagram, chart or picture carry content that text extraction misses. Render those pages to images and look at them.
2. List the recurring terms and the ideas the deck assumes the reader already knows.
3. Check any numbers, arithmetic and code in the slides. Note anything that does not add up or would probably fail.
4. Decide the story order by logic, not by slide order: the problem, the solution, how it works, then practice.

## Format

- Write like a section of a paper: one continuous narrative with a few plain headers. Do not walk through the slides one by one. Order topics by the logic of the story.
- Put the slide number in parentheses, for example (p.13), next to claims taken from the slides, so the reader can trace them.
- Write in the user's language. For Indonesian users, use Indonesian and keep technical terms in English.
- Prose first. Use a list or table only where the reader will scan or compare.

## Reader

Assume the reader does not know the frameworks, tools or vocabulary in the deck, but can follow if definitions are clear.

- Define every term the first time it appears: what it is, then what it is for or why it is used. Never name a term and give only its reason.
- Do not explain a term with another undefined term.
- Use one simple analogy and keep it consistent through the piece.
- Link new ideas to earlier material the user has studied.

## Inside each concept

Use this order: definition, then technical formulation (every variable in a formula explained), then a small worked example with numbers the reader can check, then an analysis of the example. Say why something was designed that way, not only what it is.

## Honesty

- Mark anything that is not from the slides as an added note.
- If the slides contain an error, an inconsistent number, or code that probably fails, say so and explain why. Do not silently fix it. If you did not run the code, say it is untested.
- Do not state facts you cannot support. Hedge when a detail depends on a version or setting.

## Notation

If formulas appear, write the loss as L and the gradient with a delta, and keep symbols consistent even when the slides and papers differ.

## Finish

End with a short summary paragraph. Then offer to add the explanation to the user's study notes file (markdown), keeping one section per material.
