---
name: phantom-ui
description: Design system for bold, punk-collage, "Phantom Thieves" style web pages and UI - ransom-note lettering, red/black/white slanted slabs, cut-out silhouette art, cosmetic stars, parallelogram buttons. Use this skill whenever the user asks for a page, landing page, shop, sign-in screen, mockup, menu or any UI in their own brand/theme, mentions "phantom thieves", "my style", "the heist look", ransom-note or cut-out typography, or wants a site that matches the example pages - even if they don't name the skill. Bundles the user's real assets (logo mask, stars, buttons, icons, character poses, party portraits, product images).
---

# Phantom UI

A loud, stylish, deliberately rule-breaking look: slanted red/black/white regions, cut-out lettering, big character silhouettes bursting out of their containers. The two source pages live in `references/` - **look at them before designing** (`page-1.png` landing, `page-2.png` sign-in, `page-3.png` home/shop, `page-5.png` catalog, `design-elements-sheet.png` the kit).

## The one rule that matters
Source brief, paraphrased: *break the rules a bit - offset an object, let some parts stick out even when they shouldn't. A stylish approach beats a tidy one.* So every page needs at least **two intentional rule-breaks**: a silhouette overlapping a headline, a card peeking out behind another, a star bleeding off the edge, a title that crosses a slash, a button shadow offset from its face. Never perfectly centred and boxed.

## Canvas and tokens
- Design for **1440x900**, then make it responsive (percentages / `clamp()`, slashes via `clip-path`).
- Palette (exact): red `#FF0000`, dark red `#E00000`, black `#000000`, white `#FFFFFF`, grey `#6B6C74`, yellow `#FFE926`. Supporting: maroon `#840301` (confetti ground), panel `#111`, UI grey `#D9D9D9`, cookie bar `#DBDBDB`, soft-red chip `#C94A4A`, pink "allow" `#F28B8B`.
- Mostly **three colours at a time** (red + black + white). Yellow only in the confetti pattern. Grey only for inputs, small buttons, party portraits.
- Fonts (bundled in `assets/fonts/`, wired up in `phantom.css`): **P5 Menu** (`Persona5MenuFontPrototype-Regular.ttf`) for all stylized titles, **P5 Hatty** (`p5hatty-1.ttf`) for everything else (body, buttons, labels, prices, cookie text, inputs). Never substitute other fonts.
- Use `assets/phantom.css` as the base stylesheet - it has tokens and components (`.btn`, `.btn-wrap`, `.field`, `.cookie`, `.topbar`, `.card-white/black`, `.confetti`, `.slash-*`). Copy it next to the page or inline it.

## Typography: two bundled fonts
**Titles - P5 Menu.** The ransom-note look (boxed, tilted, outlined letters) is built into the glyphs, so just set the text; do not randomise per letter. Layer it as in the originals: black glyph, white tile fill behind it, black halo around that (`.p5` in `phantom.css` does this with pseudo-elements).
- Markup: `<h1 data-ransom>Meet the crew</h1>` and include `scripts/ransom.js` (wraps the text in `.p5`; call `ransomize(el)` again after changing text). Variants: `data-ransom="red"` (red outline + red letters on black, e.g. the "Catalog" label / inactive nav) and `data-ransom="redhalo"` (white tile, red halo, e.g. the active nav item).
- Inside buttons put the title in an inner span: `<a class="btn"><span data-ransom>Start here</span></a>` (halo is dropped there automatically).
- **Glyph limits**: P5 Menu has only letters, digits and `! " # % ' ( ) , - . : ; ?`. No `$ & @ * + /` and no curly apostrophe `'`. Use a straight `'` in titles; put prices and symbols in P5 Hatty.
- Size titles big (clamp 28-72px+), rotate some (-6 to -10deg) and let them cross slashes and art.

**Everything else - P5 Hatty.** Heavy single-weight face (don't add `font-weight: bold`, it is already bold; set 400 to avoid fake bold). Has `$ & @`, accents and the curly apostrophe. White on dark, black on light, no outline. Prices like `5$`, product names, form labels, cookie text, nav chips.

## Mobile (390x844)
Design a dedicated mobile layout whenever asked for mobile (or a full site). Add `assets/mobile.css` + `assets/mobile.js` after `phantom.css`/`ransom.js`, and wrap the page in `<div class="phone m">` (max 430px, centred on desktop). It gives a sticky 60px top bar (`.m-top`: burger left, logo centre, profile icon or "Sing In" chip right), a slide-out menu from the burger (`.m-burger[data-open]`), a compact floating cookie bar, safe-area padding, and `.pad-b` to clear the cookie bar.
Rules:
- **Slashes go horizontal**: the vertical diagonal split becomes a shallow diagonal (about 10-14 degrees) across the screen, black on top, red below, with a thin white edge strip (same polygon shifted 3% lower).
- **Titles** stay big and tilted: clamp(26px, 9vw, 42px), hero up to 12vw. Stack words on separate lines.
- **Art still breaks out**: silhouettes sit bottom-right, cropped 10-14% off-screen, overlapping the slash and a title. Stars bleed off corners at 55-65% width.
- **Layout swaps**: side nav panel -> horizontal scrolling tabs; 3-up cards -> 2-up with the second column offset 26px; roster grids -> swipe carousel (scroll-snap, 72% wide cards); side summary -> stacked card plus a sticky bottom bar with total and the main button.
- **Buttons**: every `.btn` (including small grey ones and the main CTA) goes inside `<span class="btn-wrap">` so it behaves like the white ones: flat face, red slab offset behind it on hover/tap. Never give a bare `.btn` a red fill. The top-bar "Sing In" is the one exception: a plain soft-red `.btn-chip`, no slab.
- **Menu drawer**: black links panel and red slab are separated by a white edge strip, links stay inside the black part.
- **Black silhouettes need contrast**: never put a black pose on a black background; give it a red zone behind it (see the cart summary) and keep it above neighbouring cards.
- **Product showcase** (home hero card): hoodie in front, about 1.5x the height of the tees; both tees the same height, tucked behind it and poking slightly out of the card. A second black card sits behind the main one, wider (about 22px each side) and shorter (about 30-40px inset top and bottom). Title on one line, straddling the top edge.
- **Pose sprites with a flat cropped top** (e.g. `pose-11`): push them up so the cut hides under the sticky top bar. Title text goes one layer behind a character's head; never over the face.
- Tap targets 42px minimum; primary buttons full width; pill/parallelogram shapes stay.
- Mobile examples built from this skill: landing, sign-in, home, catalog, crew, cart.

## Layout language
- **Diagonal split**: pages are cut by a near-vertical slanted line (roughly 8-12° off vertical) with a thick white edge and a torn/rough border. Black on one side, red on the other (landing); maroon confetti | black panel | art (sign-in); black nav panel | red content (catalog). Build with `clip-path: polygon()` and an extra white slab behind for the edge.
- **Top bar**: 76px black strip, burger left, mask logo centred, profile icon (or "Sing In" soft-red chip) right.
- **Cosmetic stars**: the layered white/black star (`assets/ui/star-cosmetic.png`) in two corners, large, cropped by the viewport edge and overlapping red areas. Optional rotation. They never sit inside a card.
- **Cards**: very rounded (28-44px). White cards for products; a black card with a white stroke for hero showcases, with a second black card slightly larger/behind it. Title straddles the top edge of the card, and the product image pokes above it.
- **Character art** (`assets/poses/*`, `assets/party/*`): huge, cropped by the edge, overlapping slashes and headlines. Poses are black/white silhouettes with transparency; they love sitting on red. Party portraits are 3:2 grayscale-and-red tiles with name labels baked in - use them in grids or carousels.
- **Buttons**: white parallelogram with a red slab behind it. Idle = white only; hover = face nudges up-left, red slab appears offset down-right. Label in P5 Menu title lettering. Secondary buttons are small grey parallelograms with plain bold text.
- **Inputs**: grey parallelograms (slanted top and bottom), plain white bold labels, right-aligned labels are fine. A divider "OR" in white. Google sign-in is a small grey slanted button with the Google logo.
- **Cookie bar**: rounded light-grey pill pinned to the bottom with playful copy ("we don't need your cookies, but actually we do"), pink "allow cookies" pill and plain "manage cookies".
- **Copywriting**: cheeky, imperative, a little self-aware ("Show world yourself", "please buy our clothes"). Short. Typos in source ("Sing In") are intentional-looking; ask before reproducing or fixing them.

## Assets (`assets/`)
| Path | What it is |
|---|---|
| `fonts/*.ttf` | P5 Menu (titles) and P5 Hatty (body) - embed as base64 `@font-face` when publishing a single-file page |
| `ui/logo-mask.png` | white mask logo (transparent), use 44px tall in the nav, big on hero |
| `ui/star-cosmetic.png` | layered star decoration |
| `ui/button-idle.png`, `button-hover.png` | button shape references (prefer CSS `.btn`) |
| `ui/icon-profile.png`, `icon-burger.png`, `icon-burger-open.png` | white nav icons; burger-open has 3 staggered bars |
| `poses/pose-01..13.png` | silhouette poses (01-02 leaning/looking, 03-04 pointing a gun, 05 white coat sprawl, 06 hand raised, 07 phone, 08-09 legs up sitting, 10 sitting leaning, 11 slouch, 12 hand over face with red glove, 13 tiny falling figure) |
| `party/{joker,skull,mona,panther,fox,queen,noir,navi,crow}.png` | party portrait tiles |
| `products/` | `tee-graphic.png`, `tee-skull.png`, `hoodie-blank.png` (all trimmed to their edges), `hoodie-phantom.png` (hoodie with the mask logo already on the chest - always use this one for the "Phantom Thieve Hoodie", never overlay the logo with CSS), `banner-joker.jpg` |
All PNGs have real transparency. Reference them by relative path and copy what you use next to the output file; when publishing a single-file page, inline them as base64 data URIs (keep total under the size limit, resize with PIL if needed).

## Workflow
1. Read `references/layouts.md` for the exact layouts of the four example pages, then open the relevant screenshots.
2. Pick the page type, sketch the slash geometry, choose which art breaks out of its container.
3. Build HTML using `assets/phantom.css` + `scripts/ransom.js`; reuse assets rather than redrawing.
4. Check: palette only from tokens? every heading set in P5 Menu? at least two rule-breaks? a star or silhouette bleeding off an edge? nav present? works at 1440x900 and on mobile (slash flips to a horizontal diagonal; burger replaces nav)?
5. Don't add gradients, soft shadows, glassmorphism or thin elegant type - they fight the style. Hard edges, flat colour, heavy outlines.

## Known gaps
- Mask logo / star / icons were rasterised from vector artwork at ~4x; if the user needs crisp SVG, ask for the original Figma vectors.
- The Menu font is a "prototype": limited character set (see above) and text-stroke halos can show small spikes on sharp corners.
- Characters and artwork are the user's supplied assets (Persona 5-style fan material); use them only in the user's own project.
