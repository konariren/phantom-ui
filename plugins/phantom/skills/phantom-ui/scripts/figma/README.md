# Figma screen generators

Python that writes Phantom UI screens as HTML built from separate absolutely positioned objects, ready for the Figma MCP `html_to_figma` tool (cssSelector `.pg`, one frame per screen). Every object becomes its own Figma layer.

| File | What it holds |
|---|---|
| `gen.py` | Core: `S(name, W, H, K)` screen class, `page([...])`, assets as data URIs (`IMG`), desktop helpers (`topbar`, `stars`, `title` = vector ransom title, `btn`, `pill`, `card`, `txt`, `img`, `poly`), onboarding and product screens, profile/privacy screen |
| `mob.py` | Phone (390 x 844) helpers: `M(name, H)`, `top`, `bg_main`, `bg_prof`, `stars`, `b` (button), `T` (text), `field`, `error_banner`, `chips`, phone screens |
| `new.py` | Desktop checkout, camera, empty cart, size guide, delete-data modal, 404 |
| `auth.py` | Account screens A5-A9 (sign up, log in, verify code, sign-in error, forgot password), desktop and phone |
| `more.py` | A10 set new password and the guest sign-up offer card for B5 |
| `ext.py` | D9 my orders, D10 order details, E3 loading, E4 no connection, D2 "My orders / Log out" add-on |
| `outline.py` | `text_path(row)` turns a Figma text row into SVG paths in p5hatty (fallback font for missing glyphs) |

Coordinates: desktop helpers take "display units" from the 2420 px wide reference images and scale by `K = 1440/2420`; `S(..., 1)` works in plain pixels. Phone helpers work in pixels.

Run a module directly (`python3 auth.py`) to render its screens to PNG for checking (needs Playwright, `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`). Or import and build the HTML yourself:

```python
import auth, ext
from gen import page
open('screens.html', 'w').write(page([auth.D6(), ext.mD9()]))
```

Then call `html_to_figma` with `cssSelector: ".pg"` and POST the file. See `references/figma-workflow.md` for the whole pipeline (placing, labelling, outlining fonts, prototype wiring).

Helper images live in `assets/figma-img/` (clean star, hoodie shadow, the user's hoodie cut-out and model photo).
