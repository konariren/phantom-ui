# Flow to design: building Phantom UI screens in Figma

Use this with the Figma MCP tools. Load the Figma `figma-use` skill before every `use_figma` call, add `figma-add-prototyping` for prototype work, and `figma-generate-diagram` before `generate_diagram`. Call `create_session` once with the file key and reuse the session id.

Before building, read `features/<feature>/brief.md` and the FigJam flowchart linked in it (`get_figjam`), both made by the `idea-to-flow` skill. Screens, codes, labels and transitions come from there.

## 1. Generate the screens
1. Write each screen with `scripts/figma/` (see its README). Use real `<img>` tags for art and real text for labels so each becomes its own layer.
2. `html_to_figma` with `cssSelector: ".pg"` and a `nodeId` (a section). Without `nodeId` the frames land on a new page. Max 20 frames per call; one `promptId` per user request.
3. `html_to_figma` drops CSS `clip-path` and `-webkit-text-stroke`. That's why slabs are inline SVG polygons and ransom titles are outlined SVG paths (halo black stroke 0.5 em, tile white stroke 0.2 em, black letters).

## 2. Place, name and label
- Sections per lane and platform: `Desktop · B · Shop and checkout`, `Phone · B · …`. Fill `#1c1c1c`.
- Frame name: `<Area> / <code> · <name> · desktop|phone`.
- Grid: desktop columns 1700 apart (1440 + 260), main row y 280, branch row y 1600. Phone columns 600 apart, rows ~1160-1330 apart.
- Main path left to right in one row; branches in the row below, under the screen they start from.
- Above each frame, a label **group** (not a frame, or Figma prints the layer name on the canvas): Inter Bold white `code · name` (40 px desktop / 18 px phone) and Inter Regular grey `When: <user action>` (26 / 13 px). Its bottom sits 22 px (desktop) or 14 px (phone) above the frame. Width 1100 desktop, frame width on phone.
- If a label grows, move it up so it never touches the frame.
- **Note under every screen**: an instance of the `Note` component (Components page, `Size=Desktop` 600 px wide / `Size=Phone` 390 px), text property `Text`. 32 px (desktop) or 16 px (phone) below the frame, left-aligned with it. One or two sentences: what matters on this screen and why, naming the UX law or WCAG 2.2 rule behind it when there is one (Hick's law, Fitts's law, Jakob's law, law of common region, Doherty threshold; WCAG 1.4.3 contrast, 2.5.8 target size, 3.3.1 error identification, 3.3.3 error suggestion, 3.3.7 redundant entry, 3.3.8 accessible authentication). Never an open question: those stay in the brief.
- A note must not touch an arrow: if one runs down from the frame, shrink the note into the widest free gap under the frame (phone minimum about 120 px wide).

## 3. Fonts: outline p5hatty text
The design fonts are not available to the Figma agent unless the user uploads them to their Figma account (avatar > Settings > Account > Your uploaded fonts). Without that, text in p5hatty renders in a fallback font. Arial is missing too; use Arimo for field values in new components.

Outline workflow:
1. With `use_figma`, collect each visible p5hatty TEXT node in the frames: `[id, characters, fontSize, rgba, align L/C/R, width, height, lineHeight, letterSpacing, underline, frameId, matrix]`, where matrix is the text's absoluteTransform relative to the frame (`a, b, c, d, e, f`).
2. `outline.text_path(row[:11])` gives `<g id="T<id>">…</g>`; wrap it in `transform="matrix(...)"` and write one SVG per frame, sized to the frame.
3. `upload_assets` (one URL per SVG), POST with curl (`-F file=@x.svg;type=image/svg+xml`). Each upload returns `placedOnNodeId`.
4. With `use_figma`, for each imported group: flatten its vectors, compute the target absolute transform (frame abs × inverse(import abs) × vector abs), insert the vector right after its text node, set `relativeTransform` from the parent's inverse, name it `text / <chars>`, hide the text node and rename it `editable text (needs p5hatty) / <chars>`. Delete the import frame.
5. To recolour an outlined label, also set the fill on every region of its `vectorNetwork`; `node.fills` alone may not show.
6. When the fonts are installed, the hidden text nodes can be shown again and the vectors deleted.

## 4. Flow arrows on the canvas
**Clone the arrows from FigJam**: follow `references/arrows.md` (a connector pasted once from the FigJam board onto a `_service` page, cloned per transition). Fallback, when no connector is in the file: draw arrows as vectors with `setVectorNetworkAsync` (last vertex `strokeCap: "ARROW_EQUILATERAL"`), red `#FF0000`, 14 px desktop / 7 px phone, appended inside the section. Labels: Inter Bold white 34 / 20 px; for horizontal arrows a centred text box 200 / 160 px wide sitting just above the line. 
- Horizontal: from a frame's right edge +21 to the next frame's left edge −21, at y = frame top + 378 (desktop) / +354 (phone).
- To another row: elbow paths in the gaps between rows or columns; on phone, enter a frame from the side, because labels span the full frame width.
- Never route an arrow across a screen. Crossing another arrow is acceptable.

## 5. Prototype
Use the Interactivity API only (`getInteractionsAsync`, `createInteractionAsync`, `removeInteractionAsync`, `insertActionAsync`); not `reactions`.
- Click areas: invisible frames `hotspot / <label>` sized to the button (find the button through its outlined label vector's parent). Phone tap areas at least 44 × 44.
- Navigate: `{ type: "NAVIGATE_TO", destinationId, transition: { type: "DISSOLVE", easing: { type: "EASE_OUT" }, duration: 0.2 } }`. A frame can't navigate to itself.
- Menu: `OPEN_OVERLAY` of E1 with `MOVE_IN` from the right.
- Auto steps: `AFTER_DELAY` 2.5 s on the frame (C2 → C3, E3 → A1).
- Variables (collection "Prototype state", BOOLEAN): `signedIn` and `resetFlow`.
  - A6 Log in and A7 Confirm set `signedIn` true; D2 Log out and D6 Delete set it false.
  - A9 Send code sets `resetFlow` true; A5 Create account sets it false.
  - A7 Confirm: `CONDITIONAL` on resetFlow → (reset it, go to A10) else B1.
  - Every `hotspot / profile`, C3 Save look and E4 Saved looks: `CONDITIONAL` on signedIn → D1 else A5 (on A5 itself → A6).
- Flow starts: "0 App start" and "0 Phone app start" on E3; extra starts per lane.
- After wiring, read interactions back to confirm; a screenshot can't show links. Compare desktop and phone links for the same code.

## 6. Components page
Page "Components" with colour styles `Phantom / Red, Black, White, Grey, Field, Error, Text muted, Disabled`, text styles `Phantom / Button desktop, Button phone, Heading, Body, Caption, Field label` (Inter for now; switch the font to p5hatty once installed) and variant sets: Button (Kind = Black/Grey/White/Red/Disabled × Size = Desktop/Phone, text property Label), Input (State = Default/Error × Size), Pill (Kind), Top bar (Size), Card / White. Build new screens from these.

## 7. Presentation page
Cover, overview, user-flow map (white cards = screens, red = success, red outline = error/edge; badges carry the codes; a Global group for E-lane screens) and the design system frame. Keep the flow map's codes in sync with the frames.

## 8. Check and save
- Screenshot every new frame and each changed section: labels clear of frames, no arrow across a screen, every flowchart node present, characters not cut off.
- `save_file_version` before and after big edits.
- Keep the brief, the FigJam board, the flow map and the frames in step: same codes, same screens.
