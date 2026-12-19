# phantom — from idea to layout in the Phantom Thieves style

A Claude Code plugin with four skills that take a feature idea to Figma screens for mobile and web, in a bold, punk-collage "Phantom Thieves" design style.

```
idea → product-brainstorming → grilling → idea-to-flow → brief + FigJam flowchart → phantom-ui → mobile and web in Figma
```

## Install

```
/plugin install phantom --marketplace konariren/phantom-ui
```

Or in two steps:

```
/plugin marketplace add konariren/phantom-ui
/plugin install phantom@konariren-phantom
```

Restart Claude Code, then check the four skills with `/plugin` → phantom.

## The four skills

| Skill | From | Job | Result |
|---|---|---|---|
| `product-brainstorming` | Anthropic, Apache 2.0 | explores the problem and 5–7 solutions, helps pick one | one direction |
| `grilling` | Matt Pocock, MIT | numbered question rounds with recommended answers until every decision is made | agreed decisions |
| `idea-to-flow` | konariren | turns the decisions into a brief and a flowchart of screens with codes | `features/<feature>/brief.md` and a FigJam board |
| `phantom-ui` | konariren | builds the screens from the brief and the flowchart in the Phantom Thieves style | Figma sections for mobile and web |

The screen code (lane letter + step, e.g. F1, F2) is the shared key: the same in the brief, the flowchart and the Figma frame names.

## Run the whole path

In your product folder, in one Claude Code chat:

1. `Let's brainstorm <feature> for the Phantom Thieves shop.`
2. `Grill me on this direction.`
3. `Turn our decisions into a brief and a flowchart. Feature: <feature>.`
4. `Build the mobile and web screens from features/<feature>/brief.md and the FigJam flowchart. File: <Figma link>.`

## Layout

```
.claude-plugin/marketplace.json
plugins/phantom/
├── .claude-plugin/plugin.json        # version 1.2.0
└── skills/
    ├── product-brainstorming/        # SKILL.md + LICENSE (unchanged)
    ├── grilling/                     # SKILL.md + agents/ + LICENSE (unchanged)
    ├── idea-to-flow/                 # SKILL.md + references/brief-template.md, flow-rules.md
    └── phantom-ui/                   # SKILL.md, assets/, references/, scripts/
```

## Licences and rights

product-brainstorming and grilling keep their own licences (see their `LICENSE` files) and are not modified. The fonts, mask logo and character art in phantom-ui imitate Atlus's Persona 5 and are fan material for a student project; keep the repository private, or get the rights before publishing them.
