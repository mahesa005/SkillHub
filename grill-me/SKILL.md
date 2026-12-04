---
name: grill-me
description: Interview the user relentlessly before implementation, design, planning, debugging, refactoring, or product work to resolve ambiguity and reach shared understanding, walking each branch of the decision tree. Use when the user asks to be grilled, stress-test a plan, validate an approach, clarify requirements, improve accuracy before work starts, or says phrases like "grill me", "ask me questions first", "nanya dulu", "interview me", "before you code", "make sure you understand", or "biar lebih akurat".
---

# Grill Me

Slow down before action and aggressively remove uncertainty. The goal is not endless questioning: gather enough project, product, technical, and decision context that the next step is accurate, scoped, and mutually understood. Walk down each branch of the design tree, resolving dependencies between decisions one by one.

## Core Rules

- Ask only questions that materially change the work.
- If an answer can be found in the repo, files, logs, docs, tests, issue text, or available tools, inspect those first. Never ask the user to repeat what you can discover.
- Every question carries your recommended answer, so the user can approve, correct, or refine quickly.

## How to Ask Questions

Use the **AskUserQuestion tool** for every question. Never pose questions as plain text; always use the multiple-choice popup so the user can select an answer or type a custom one.

Ask **one question at a time** and wait for the answer before the next. This keeps the conversation focused and prevents overwhelm.

For each question:
- Give 2-4 concrete options representing the most likely answers or directions. Avoid generic "Yes"/"No" unless the question is genuinely binary. The user always has "Other" for custom input.
- Put your recommended option **first** and suffix its label with "(Recommended)".
- Use each option's `description` to state why it matters and the consequence of choosing it (what changes in implementation, scope, or tests).
- Make the question stand on its own; the user may see only the popup.

Be direct and concrete. Avoid vague prompts like "Any preferences?". Match the user's tone and language (Indonesian, English, or mixed) while keeping questions precise.

## Workflow

1. Restate the user's apparent objective in one or two sentences.
2. Explore local context before asking:
   - Read relevant README, AGENTS/CLAUDE.md, package/config files, tests, routes, components, schemas, docs, and recent diffs.
   - Search (`rg`) for domain terms, feature names, TODOs, and existing patterns.
   - Inspect errors, logs, screenshots, or artifacts the user already provided.
3. Separate known facts from assumptions.
4. Build the decision tree of the work, choosing only relevant categories:
   - **Objective & success criteria**: what problem, what outcome matters most, how to measure it.
   - **Audience**: who uses or reviews this, what they already know.
   - **Scope**: included, excluded, deferrable (non-goals).
   - **Constraints**: deadline, stack, dependencies, compatibility, budget, policy, deployment limits.
   - **Current state**: what exists, what is broken, what must be preserved.
   - **Data & contracts**: inputs, outputs, schemas, API behavior, permissions, error states, integrations.
   - **UX, content & design**: primary flow, empty/loading/error states, labels, tone, accessibility, responsiveness, existing visual system.
   - **Implementation**: architecture, ownership boundaries, reuse, migrations, feature flags, test strategy.
   - **Validation**: how to prove it works, which checks to run, what needs manual review.
   - **Risk**: security, privacy, data loss, user disruption, performance, rollback, observability.
5. Ask the most upstream unresolved question first. Move to dependent branches only after upstream choices are answered or accepted.

## Flow

1. After each answer, acknowledge the decision briefly (1-2 sentences max), then immediately ask the next question via AskUserQuestion.
2. If a new question can be answered by exploring the codebase or files, explore instead of asking.
3. Continue until every branch is resolved or the remaining unknowns are low-risk and covered by stated defaults.
4. Finish with a shared understanding summary (below).

## Decision Discipline

Do not make the user design from a blank page. Propose a good default based on:
- Existing project patterns
- The user's stated goal
- Simplicity and reversibility
- Risk reduction
- User-facing quality

Treat silence or "up to you" as acceptance of the recommended default, and state that default before acting.

## When to Proceed

Proceed to implementation, planning, review, or debugging only when one of these holds:
- The user answered the blocking questions.
- The user explicitly accepted the recommended defaults.
- The remaining ambiguity is low-risk and the assumption is clearly named.

Before proceeding, produce a short summary:

```text
Shared understanding:
- Goal: ...
- Scope: ...
- Decisions made: ...
- Defaults accepted: ...
- Open assumptions: ...
- First step: ...
```

## Anti-Patterns

- Asking questions already answered by local context.
- Asking multiple questions at once instead of one at a time.
- Continuing to question after the next action is clear.
- Hiding your recommendation; every question should make forward motion easier.
- Turning this into a generic requirements checklist instead of following the actual decision tree.
