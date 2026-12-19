# Changelog

## 1.2.0 · 2026-12-19
- Note under every screen: `Note` component (Desktop / Phone), placement and wording rules with UX laws and WCAG 2.2.
- Flow arrows cloned from a FigJam connector (`references/arrows.md`), vectors only as a fallback.

## 1.1.0 · 2026-12-19
- The repository is now the **phantom** Claude Code plugin with four skills: product-brainstorming (Anthropic, Apache 2.0), grilling (Matt Pocock, MIT), idea-to-flow and phantom-ui.
- idea-to-flow is its own skill: writes features/<feature>/brief.md and the FigJam flowchart; new features get lane F onward.
- phantom-ui hands off to and from the other skills by name.

## 1.0.0 · 2026-12-19
- Added "From idea to screens": screen codes, brief template, FigJam flowchart rules (now in the idea-to-flow skill), adapted from the "From idea to layout" tutorial.
- Added "Flow to design" for Figma (`references/figma-workflow.md`): sections, frame names, label groups, flow arrows, outlining p5hatty, prototype with signedIn / resetFlow variables, Components page, checks.
- Added the 41-screen catalogue, sample data, pose choices and proposed product answers (`references/screens.md`).
- Added the Figma screen generators (`scripts/figma/`) and their helper images (`assets/figma-img/`).
- Flow changes: onboarding opens the try-on; sign-up only when needed; guest checkout; account screens A5-A10; My orders and Order details (D9, D10); Log out; Loading and No connection (E3, E4).
- "Sing In" is now "Sign In".
- Bundled the `product-brainstorming` (Anthropic, Apache 2.0) and `grilling` (Matt Pocock, MIT) skills unchanged with their licences (now separate skills in the plugin), as the first two steps of the pipeline.
