---
name: idea-to-flow
description: "v1.1.0 — Idea to flow for the Phantom Thieves shop: turns the decisions from product-brainstorming and grilling into a feature brief (features/<feature>/brief.md) and a FigJam flowchart of screens with codes, which the phantom-ui skill then builds in Figma. Use after brainstorming or grilling, or whenever a feature needs a brief, a screen list, screen codes or a user-flow diagram before design. Triggers: brief, user flow, flowchart, screen list, screen codes."
---

# Idea to flow

Step 3 of the Phantom plugin: **product-brainstorming → grilling → idea-to-flow → phantom-ui (flow to design)**.

**Input:** the decisions agreed earlier in this conversation (after product-brainstorming and grilling), or a short feature description.
**Output, for the phantom-ui skill:**
1. `features/<feature>/brief.md`, written from `references/brief-template.md` (in the user's project folder, `<feature>` in kebab-case).
2. A FigJam flowchart of the feature's screens, drawn by the rules in `references/flow-rules.md`, linked from the brief.

This skill does not brainstorm again and does not build layouts.

## Order

1. Collect the decisions from the conversation. If the brief still needs something (platforms, states, limits), ask, **one question at a time**. Never re-ask what grilling already settled.
2. Write the flows step by step and the screen list with codes.
3. Show the flows and the screen list. Wait for the user's "ok".
4. Write `features/<feature>/brief.md`.
5. Draw the flowchart in FigJam with the Figma MCP `generate_diagram` tool (load the `figma-generate-diagram` skill first; create a FigJam file with `create_new_file` if there is none). Put the board link in the brief's "Flowchart" section.
6. Cross-check both ways: every screen in the brief is a node on the flowchart with the same code, and every screen node on the flowchart is a row in the brief. Report the check to the user as a short table.

## Hard rules

1. **Don't invent facts**: numbers, limits, copy. A missing answer is an open question in the brief, or a clearly labelled proposal.
2. **Screen code** = lane letter + step number. A new feature gets its own lane letter after the shop's existing lanes A–E (the first new feature is **F**: F1, F2…), unless the user names one. One code is one screen in every file.
3. **Every state is a screen** when it changes what the user sees: empty, loading, error, success, offline. Each gets a code.
4. **Transition label** = the user's action in their words ("tapped Save", "picked size M"). An automatic step (the system moves on) has no label.
5. **System checks are diamonds without a code** ("Payment OK?", "Signed in?"). They are not screens.
6. **Mobile and web share codes.** A screen that exists on one platform only is marked in the screens table.
7. **One set of sample data** across all screens: the shop's buyer, product and prices from the phantom-ui skill (`references/screens.md`).
8. Hand off to the phantom-ui skill for the layouts.

## The shop's existing flow (for context)

Lanes: A Onboarding and account (A1–A10), B Shop and checkout (B1–B9), C Virtual try-on (C1–C8), D Profile, account and privacy (D1–D10), E Global (E1–E4). Onboarding leads straight into the try-on; sign-up only when saving a look, opening the profile, after a guest order or from the menu; guest checkout is allowed; every error screen offers one way back. Connect a new feature to these screens by code (for example "from B2 · Product").
