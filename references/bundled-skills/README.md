# Bundled third-party skills

Two skills are bundled with their text unchanged, each with its licence. Their `SKILL.md` files are renamed to `product-brainstorming.md` and `grilling.md`, because a saved skill can hold only one SKILL.md. They are bundled so the Phantom UI pipeline works even when they aren't installed separately.

| Folder | Author | Licence | Used for |
|---|---|---|---|
| `product-brainstorming/` | Anthropic (knowledge-work-plugins) | Apache 2.0, see its `LICENSE` | step 1: explore the problem and 5-7 solutions, pick one direction |
| `grilling/` | Matt Pocock (mattpocock/skills) | MIT, see its `LICENSE` | step 2: numbered question rounds with recommended answers until every decision is settled |

Sources: github.com/anthropics/knowledge-work-plugins (product-management/skills/product-brainstorming) and github.com/mattpocock/skills (skills/productivity/grilling). Keep them unedited so they can be refreshed by copying again; put Phantom UI rules in `../idea-to-flow.md` instead.
