# Example builds
Source for the finished pages in `../examples/` (screenshots). Each page is one self-contained HTML file: `{{CSS}}`, `{{JS}}` and `{{IMG:path}}` placeholders are replaced by a build script that inlines `assets/phantom.css`, `assets/mobile.css`, the scripts, the fonts (base64) and the images (base64, resized).
- `build.py` + `pages.py`: the six mobile pages (landing, sign-in, home, catalog, crew, cart). Run `python3 pages.py`.
- `desktop-crew.tpl.html`, `desktop-cart.tpl.html` + `build_desktop.py`: the two desktop pages.
Paths inside are absolute (`/home/claude/phantom-ui/`, `/mnt/user-data/outputs/`) - change them to where the skill is installed. Copy these patterns rather than starting from scratch.
