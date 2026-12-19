---
name: phantom-ui
description: Design system and workflow for bold, punk-collage "Phantom Thieves" style web pages, shops and apps, desktop and mobile - ransom-note titles, red/black/white slanted slabs, cut-out silhouette art, cosmetic stars, parallelogram buttons. Use whenever the user asks for a page, shop, catalog, cart, sign-in, account, checkout, mockup, mobile version or menu in their own brand/theme, mentions "phantom thieves", "my style", "the heist look" or ransom-note typography, or wants something matching their example pages - even if they don't name the skill. Also covers the path from idea to screens - product brief, screen codes, FigJam user-flow chart - and "flow to design" in Figma (frames, labels, flow arrows, clickable prototype, components), plus exporting pages as PDF/SVG/PNG. Bundles the user's real fonts, logo, stars, icons, 13 character poses, 9 party portraits and product images.
---

# Phantom UI

A loud, stylish, deliberately rule-breaking look: slanted red/black/white regions, cut-out title lettering, big character silhouettes bursting out of their containers. Before designing, look at the finished pages in `references/examples/` (8 screenshots) and the user's originals in `references/` (`page-1.png` landing, `page-2.png` sign-in, `page-3.png` home, `page-5.png` catalog, `design-elements-sheet.png` the kit). `references/layouts.md` describes the four original layouts in words.

## The one rule that matters
Source brief, paraphrased: *break the rules a bit - offset an object, let some parts stick out even when they shouldn't. A stylish approach beats a tidy one.* Every page needs at least **two intentional rule-breaks**: a silhouette overlapping a headline, a card peeking out behind another, a star bleeding off the edge, a title crossing a slash, a button slab offset from its face. Never perfectly centred and boxed.

## Quick start
1. Copy what you need from `assets/` next to your page (or inline it for a single-file page, see Publishing).
2. Include `assets/phantom.css` (+ `assets/mobile.css` for mobile) and `scripts/ransom.js` (+ `assets/mobile.js` for mobile).
3. Titles: `<h1 data-ransom>Meet the crew</h1>`. Buttons: `<span class="btn-wrap"><a class="btn"><span data-ransom>Start here</span></a></span>`.
4. Copy a pattern from `references/example-builds/` instead of starting from nothing.

## Tokens
- Canvas: design desktop at **1440x900**, mobile at **390x844**.
- Palette (exact): red `#FF0000`, dark red `#E00000`, black `#000`, white `#FFF`, grey `#6B6C74`, yellow `#FFE926`. Supporting: maroon `#840301` (confetti ground), panel `#111`, UI grey `#D9D9D9`, cookie bar `#DBDBDB`, soft-red chip `#C94A4A`, pink "allow" `#F28B8B`.
- Mostly **three colours at a time** (red + black + white). Yellow only in the confetti pattern and highlights. Grey only for inputs, small buttons, portraits.
- No gradients, soft shadows, glassmorphism or thin elegant type. Hard edges, flat colour, heavy outlines.

## Typography: two bundled fonts (never substitute others)
**Titles - P5 Menu** (`assets/fonts/Persona5MenuFontPrototype-Regular.ttf`). The ransom-note look (boxed, tilted, outlined letters) is built into the glyphs; do not randomise per letter. `.p5` in `phantom.css` layers it like the originals: black glyph, white tile fill, black halo.
- `data-ransom` wraps the text; call `ransomize(el)` again after changing an element's text. Variants: `data-ransom="red"` (red outline + red letters on black, e.g. the "Catalog" label) and `data-ransom="redhalo"` (white tile, red halo, e.g. the active nav item).
- Inside buttons put the title in an inner span; the halo is dropped and size follows the button (`.btn [data-ransom]`).
- **Glyph limits**: only letters, digits and `! " # % ' ( ) , - . : ; ?`. No `$ & @ * + /`, no curly apostrophe. Use a straight `'` in titles; prices and symbols go in P5 Hatty.
- Size titles big (clamp 28-72px), rotate some (-6 to -10deg), let them cross slashes and art.

**Everything else - P5 Hatty** (`assets/fonts/p5hatty-1.ttf`): body, buttons, labels, prices (`5$`), cookie text, inputs. Single heavy weight; keep `font-weight: 400` (no fake bold). White on dark, black on light, no outline.

## Layout language (desktop)
- **Diagonal split**: near-vertical slanted line (8-12 degrees off vertical) with a thick white edge. Black one side, red the other (landing); maroon confetti | black panel | art (sign-in); black nav panel | red content (catalog). Use `clip-path: polygon()` plus a white slab behind for the edge.
- **Top bar**: black strip, burger left, mask logo centre, profile icon (or "Sign In" soft-red chip) right.
- **Cosmetic stars** (`ui/star-cosmetic.png`): two corners, large, cropped by the viewport edge, overlapping red. Never inside a card.
- **Cards**: very rounded (28-44px). White for products; black with white stroke for hero showcases, with a second black card behind it. Title straddles the top edge; product art pokes above it.
- **Character art** (`poses/*`, `party/*`): huge, cropped by an edge, overlapping slashes and headlines, sitting on red. Party portraits are 3:2 tiles with names baked in.
- **Buttons**: white parallelogram; on hover the face nudges up-left and a red slab appears offset down-right (`.btn-wrap`). Secondary buttons are small grey parallelograms.
- **Inputs**: grey slanted parallelograms (`.field`), each skewed slightly differently; plain white labels; "OR" divider; Google button is a small grey slanted button with the Google logo.
- **Cookie bar**: rounded light-grey pill pinned to the bottom, playful copy ("we don't need your cookies, but actually we do"), pink "allow cookies" pill, plain "manage cookies".
- **Copy**: cheeky, imperative, short ("Show world yourself", "Steal it", "drop it"). The original designs said "Sing In"; the user approved fixing it to "Sign In".

## Mobile (390x844)
Add `assets/mobile.css` + `assets/mobile.js` after the desktop files and wrap the page in `<div class="phone m">`. You get a sticky 60px top bar (`.m-top`), a slide-out menu from the burger (`.m-burger[data-open]`), a compact cookie bar, safe-area padding and `.pad-b` to clear the cookie bar.
- **Slashes go horizontal**: shallow diagonal (10-14 degrees), black above, red below, thin white edge strip (same polygon 3% lower).
- **Art still breaks out**: silhouettes bottom-right, cropped 10-14% off-screen, overlapping the slash. Stars bleed off corners at 55-65% width.
- **Layout swaps**: side nav -> horizontal tabs; 3-up cards -> 2-up with the second column offset 26px; roster grid -> swipe carousel (scroll-snap, 72% cards); side summary -> stacked card plus sticky bottom bar with total and main button.
- **Buttons**: every `.btn`, including small grey ones, sits inside `.btn-wrap`. Never give a bare `.btn` a red fill. The top-bar "Sign In" is the one exception: a plain soft-red `.btn-chip`, no slab.
- **Menu drawer**: black links panel and red slab separated by a white edge strip; links stay inside the black part.
- **Black silhouettes need contrast**: never a black pose on black; give it a red zone and keep it above neighbouring cards (see the cart summary).
- **Product showcase**: hoodie in front at about 1.5x the tees' height; both tees the same height, tucked behind and poking out of the card; second black card behind, wider (22px a side) and shorter (30-40px inset). Title on one line across the top edge.
- **Cropped sprites** (e.g. `pose-11` has a flat top): push them up so the cut hides under the sticky top bar. Title text goes one layer behind a character's head, never over the face.
- Tap targets 42px minimum; shapes stay slanted.

## Assets (`assets/`)
| Path | What it is |
|---|---|
| `phantom.css`, `mobile.css`, `mobile.js` | tokens, components, mobile layer; `@font-face` points at `../fonts/` |
| `fonts/*.ttf` | P5 Menu (titles), P5 Hatty (body) |
| `ui/logo-mask.png` | white mask logo, transparent; 42-44px in nav, big on hero |
| `ui/star-cosmetic.png` | layered star |
| `ui/icon-profile.png`, `icon-burger.png`, `icon-burger-open.png` | white nav icons |
| `ui/button-idle.png`, `button-hover.png` | button shape references (prefer CSS) |
| `poses/pose-01..13.png` | silhouettes: 01-02 leaning/looking back, 03-04 pointing a gun, 05 white coat sprawl, 06 hand raised, 07 phone, 08-09 legs up sitting, 10 sitting leaning, 11 slouch with smile (flat top), 12 hand over face with red glove, 13 tiny falling figure |
| `party/{joker,skull,mona,panther,fox,queen,noir,navi,crow}.png` | portrait tiles |
| `products/` | `tee-graphic.png`, `tee-skull.png`, `hoodie-blank.png` (trimmed), `hoodie-phantom.png` (mask logo already on the chest: always use this for the "Phantom Thieve Hoodie", never overlay the logo in CSS), `banner-joker.jpg` |
| `figma-img/` | helpers for the Figma generators: clean star, hoodie shadow, the user's hoodie cut-out and model photo |
All PNGs have real transparency.

## Publishing a single-file page
Inline everything: CSS, JS, fonts and images as base64 data URIs (resize images first: poses 650-900px, party 420-620px, UI 500-700px, products 400px). Embedded `@font-face` data URIs work in published pages. See `references/example-builds/`.

## From idea to screens (multi-screen work)
For anything bigger than one or two screens, settle the flow before designing. The design step builds only what the brief and the flowchart contain.
This skill is the last step of the Phantom plugin: **product-brainstorming → grilling → idea-to-flow → phantom-ui**.
0. **Idea and decisions** (new features): the `product-brainstorming` skill, then the `grilling` skill. Skip what the user has already decided.
1. **Idea to flow**: the `idea-to-flow` skill writes `features/<feature>/brief.md` and the FigJam flowchart. Don't build from a feature name alone: no brief or flowchart means run idea-to-flow first.
2. **Screen codes**: lane letter + step (A Onboarding and account, B Shop and checkout, C Virtual try-on, D Profile, account and privacy, E Global). The same code goes in the brief, the flowchart, the frame name `<Area> / <code> · <name> · desktop|phone` and the label above each frame. The current 41 screens, sample data and flow decisions are in `references/screens.md`.
3. **Flow to design** (this skill): read `features/<feature>/brief.md` and the FigJam board linked in it (`get_figjam`), then build the frames in Figma with `scripts/figma/` and follow `references/figma-workflow.md`: sections per lane, "code · name / When:" label groups, a `Note` component under every screen (what matters and why, with the UX law or WCAG 2.2 rule), red flow arrows cloned from FigJam (`references/arrows.md`) that never cross a screen or a note, outlined p5hatty text, a clickable prototype with `signedIn` / `resetFlow` variables, and the Components page.
4. **Keep everything in step**: a new screen gets a code, a brief row, a flowchart node and a frame before it is designed. After any change, update the brief, the FigJam board, the Presentation flow map and the frames together.

Flow rules for this shop: onboarding leads straight into the try-on; sign-up only when saving a look, opening the profile, after a guest order or from the menu; guest checkout allowed; every error screen offers one way back; one set of sample data everywhere.

## Exporting pages
Both scripts render headless Chromium (Python Playwright, `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`) and take `page.html:mobile` or `page.html:desktop` arguments.
- **Figma / editable SVG**: `python3 scripts/export_figma_svg.py OUT_DIR page.html:mobile ...` walks the real layout and writes a clean layered SVG per page: named layers (`land`, `red`, `edge`, `star-cosmetic`, `pose-02`, `button-Start-here`...), live text in the two fonts ("Persona 5 Menu Font Prototype", "p5hatty" - must be installed in Figma), ransom titles as `halo` / `tile` / `letters` layers, slabs as polygons, cards as rounded paths, CSS rotations kept as transforms, images named after the asset files. Drag the SVG into Figma. A native `.fig` cannot be written. Verified by re-rendering each SVG against the page (mean pixel difference 1-9 of 255, mostly round vs miter outline corners). When adding new components, keep real `<img>` tags for art and real text for labels so they export as separate layers.
- **PDF / PNG**: `python3 scripts/export_pages.py OUT_DIR page.html:mobile ...` writes a full-height vector PDF per page (live text, fonts embedded), a 2x PNG and a combined `all-pages.pdf`.
Both pin `vh` to the first screen, move the cookie bar to the bottom of the page, make the cart bar static and wrap catalog tabs. For loose objects hand over `assets/` (individual transparent PNGs).

## Gotchas learned the hard way
- **CSS specificity**: `.m [data-ransom]` (0,2,0) beats a page rule like `.land h1` (0,1,1). To size a title on a mobile page use `.m .land [data-ransom]`. `.m-top a` and `.m a` also override anything weaker: style `.btn-chip` as `.m-top .btn-chip`.
- `[hidden]{display:none!important}` is in `phantom.css`: without it any `display:flex` rule (e.g. `.row`) un-hides `hidden` elements (the cart showed "Code HEIST -0$" with no code).
- Never paint a red layer over a bare `.btn` (it once covered every grey button); the slab lives on `.btn-wrap::before`.
- `vh`/`svh` units behave differently in print: pin them (see the export script) or use px for one-screen heroes.
- Fixed/sticky elements land in odd places in full-page captures; the export script handles the cookie bar and cart bar.

## Workflow
1. Read `references/layouts.md`, open the matching example screenshot, then build. For several screens, start with "From idea to screens" above.
2. Choose the page type, sketch the slash geometry, pick which art breaks out of its container.
3. Build with `phantom.css`, `ransom.js` and the assets; never redraw what exists.
4. Check: palette only from tokens? every title in P5 Menu, everything else in P5 Hatty? two rule-breaks? a star or silhouette bleeding off an edge? every button wrapped? black art on red, not black? works at 390 and 1440 wide?

- **Figma**: the agent can't see fonts installed only on the user's computer; they must be uploaded to the user's Figma account, otherwise outline the text (`references/figma-workflow.md`). A label built as a frame shows its layer name on the canvas, so use groups. A prototype link can't point a frame at itself. Arrow vectors imported from SVG keep region fills, so recolour the regions too.
- **Forms on red/black**: use poses with little white fill behind forms (pose-01, 02, 06, 07, 08, 09, 11) and hide a sprite's flat cut edges behind a card or off the frame edge.

## Known gaps
- Logo, star and icons were rasterised from vector artwork at about 4x; ask for the original Figma vectors if crisp SVG is needed.
- P5 Menu is a prototype font: limited glyph set, and text-stroke halos can show small spikes on sharp corners.
- The HTML example builds cover Crew and Cart on desktop. The full 41-screen shop exists as Figma frames, generated by `scripts/figma/`.
- Characters and artwork are the user's supplied fan material; use only in the user's own project.
