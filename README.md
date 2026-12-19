# phantom-ui

A Claude skill for a bold, punk-collage "Phantom Thieves" design style, plus the workflow that takes a product idea to finished Figma screens.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill itself: tokens, typography, layout rules, mobile rules, the idea-to-screens pipeline, gotchas |
| `assets/` | Fonts, logo, stars, icons, 13 character poses, 9 party portraits, product images, CSS/JS, Figma helper images |
| `references/` | Original designs and example screenshots, layout notes, the screen catalogue, brief template, idea-to-flow and Figma workflow guides |
| `references/bundled-skills/` | `product-brainstorming` (Anthropic, Apache 2.0) and `grilling` (Matt Pocock, MIT), unchanged, each with its licence |
| `scripts/` | Ransom-title script, PDF/PNG and SVG exporters, and `scripts/figma/` screen generators for the Figma MCP |

## Using it

- **Claude app:** zip this folder (with `SKILL.md` at the top of the folder) and add it as a skill.
- **Claude Code:** put the folder in `~/.claude/skills/phantom-ui/` or in a plugin's `skills/` folder.

## Licences and rights

The two bundled skills keep their own licences (see their `LICENSE` files). The fonts, mask logo and character art imitate Atlus's Persona 5 and are fan material for a personal project; keep the repository private, or get the rights before publishing them.
