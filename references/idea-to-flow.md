# From idea to flow (before any screen is designed)

Adapted for Phantom UI from the "From idea to layout" tutorial. The idea: the design step builds only what the brief and the flowchart contain. Think about the product first, then design.

## The pipeline

1. **Explore the idea**: follow `references/bundled-skills/product-brainstorming/product-brainstorming.md` (Anthropic, Apache 2.0) to explore the problem and 5-7 different solutions, then pick one direction.
2. **Settle the decisions**: follow `references/bundled-skills/grilling/grilling.md` (Matt Pocock, MIT) for numbered question rounds, each with a recommended answer, until platforms, states, limits and edge cases are agreed.
   Both are bundled unchanged with their licences in `references/bundled-skills/`; keep them that way so they can be refreshed from their sources. The brief starts where grilling ends and does not brainstorm again.
3. **Idea to flow** (this file): write the brief and draw the flowchart.
4. **Flow to design** (`references/figma-workflow.md`): build the screens in Figma from the brief and the flowchart.

If the user asks for many screens and there is no brief or flowchart yet, do step 3 first. Show the screen list and wait for an OK before writing files or designing.

## The screen code is the shared key

Every screen gets a code: a lane letter plus a step number. The same code appears in the brief, on the FigJam flowchart, in the Figma frame name and in the screen label, on desktop and phone.

Phantom UI lanes:

| Lane | Name | Codes |
|---|---|---|
| A | Onboarding and account | A1-A10 |
| B | Shop and checkout | B1-B9 |
| C | Virtual try-on | C1-C8 |
| D | Profile, account and privacy | D1-D10 |
| E | Global (menu, errors, loading) | E1-E4 |

The full list is in `references/screens.md`.

## Rules for the brief

- Use `references/brief-template.md`.
- Don't invent facts (numbers, limits, copy). A missing answer becomes an open question, or a clearly labelled proposal the user can change.
- Empty, error and loading states that change the screen are screens of their own, with a code.
- A "When:" entry is the user's action in their words ("tapped Place order"), never a state name.
- Desktop and phone share codes. A screen on one platform only is marked in the table.
- Keep one set of sample data everywhere (see `references/screens.md`).

## Rules for the flowchart (FigJam)

Draw it with the Figma MCP `generate_diagram` tool (load the `figma-generate-diagram` skill first). Use Mermaid `flowchart LR`.

- One lane per `subgraph`, titled "A · Name", in the order the user travels.
- Screens are rectangles: `a1["A1 · Pick your vibe"]`.
- System checks are diamonds with no code, because they are not screens: `payOk{"Payment OK?"}`. Phantom UI uses: height in range, size in stock, payment OK, pose found, JPG or PNG, any saved looks, email valid, details correct, resetting password, signed in.
- Start and end are ovals. Push, SMS and email events are parallelograms.
- Every arrow between screens carries the user's action. An automatic step (the system moves on) has no label.
- Node ids in camelCase, never `end`, `graph` or `subgraph`; no emoji, HTML or `\n` in labels; quote labels that contain symbols.
- Colour sparingly: screens black with white text, decisions white with a red outline, start/end red.
- After generating, check every brief row has a node with the same code and put the board link in the brief.
- To update the board, delete the old nodes with `use_figma` on the FigJam file and generate again into the same file, so the user doesn't collect duplicate boards.

## Flow decisions already made for this shop

- Onboarding (A1-A3) leads straight into the try-on (C1). Sign-up is never forced before trying something on.
- Sign-up (A5) appears only when the user saves a look, opens the profile while signed out, taps Create account after a guest order (B5) or taps Sign In in the menu.
- Checkout works as a guest.
- Password reset: A9 sends a code, A7 verifies it, A10 sets the new password.
- Log out (D2) and confirming Delete data (D6) sign the user out and return home.
- The app opens on E3 Loading, which moves to A1 after 2.5 s.
