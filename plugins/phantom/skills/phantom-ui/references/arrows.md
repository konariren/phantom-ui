# Flow arrows cloned from FigJam

A design file can't create connectors from a script (`figma.createConnector` is FigJam-only), but it can **clone a connector that is already in the file**. So the arrows come from the FigJam flowchart:

**One-time setup (by hand):** open the feature's FigJam board, select any arrow, copy it (Cmd/Ctrl + C), and paste it into the product's Figma design file on a page called `_service`. The skill finds it there and clones it for every transition.

## Rules
- One transition on the flowchart = one arrow, with the same label as the FigJam arrow (the user's action).
- Same row: from the screen's right edge to the next screen's left edge (`RIGHT` → `LEFT`).
- To the next row (a branch or the next lane): a vertical arrow from the bottom of the screen to the top of the screen below (`BOTTOM` → `TOP`). Arrange screens so this is a straight drop, never a diagonal.
- Straight line (`STRAIGHT`), weight 4, arrowhead only at the end, colour red `#FF0000` so it reads on the dark section, black screens and white screens.
- Never across a screen and never across a note. If one would, move the screens first.
- Layer name `Arrow · <label>`; a clone keeps the source's name, so rename it.
- Deleting a screen deletes the arrows attached to it: re-attach (`connectorStart` / `connectorEnd`) to the new screen first, then delete the old one.

## Code (use_figma)
```js
// 1. Find the connector pasted from FigJam (any page)
let src = null;
for (const p of figma.root.children) {
  await p.loadAsync();
  src = p.findAllWithCriteria({ types: ['CONNECTOR'] })[0];
  if (src) break;
}
if (!src) throw new Error('No FigJam arrow in this file: paste one onto the _service page first');

// 2. One clone per transition
async function connect(section, from, to, label, vertical = false) {
  const a = src.clone();
  section.appendChild(a);
  a.connectorStart = { endpointNodeId: from.id, magnet: vertical ? 'BOTTOM' : 'RIGHT' };
  a.connectorEnd   = { endpointNodeId: to.id,   magnet: vertical ? 'TOP' : 'LEFT' };
  a.connectorLineType = 'STRAIGHT';
  a.connectorStartStrokeCap = 'NONE';
  a.connectorEndStrokeCap = 'ARROW_LINES';
  a.strokeWeight = 4;
  a.strokes = [{ type: 'SOLID', color: { r: 1, g: 0, b: 0 } }];
  await figma.loadFontAsync(a.text.fontName);
  a.text.characters = label;          // the user's action, as on the FigJam arrow
  a.name = `Arrow · ${label}`;
  return a;
}
```

## Fallback
If there is no connector in the file and the user can't paste one, draw the arrow as a vector (see `figma-workflow.md`, step 4) and tell the user the arrows are drawn, not cloned from FigJam.
