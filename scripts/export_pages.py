#!/usr/bin/env python3
"""Export phantom-ui HTML pages to vector PDF (+ SVG via pdftocairo, + PNG preview).
Usage: python3 export_pages.py OUT_DIR page.html:mobile page2.html:desktop ...
Mobile = 390x844 viewport, desktop = 1440x900. Needs Python Playwright + Chromium (PLAYWRIGHT_BROWSERS_PATH) and poppler-utils.
Layout vh units are pinned to the first screen so the tall PDF page matches the on-screen design."""
import os, sys, subprocess
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
from playwright.sync_api import sync_playwright
SIZES = {'mobile': (390, 844), 'desktop': (1440, 900)}
def css(vh):
    return (f".phone{{min-height:{vh}px!important}} .stage{{min-height:0!important}} .hero{{min-height:{vh}px!important}} "
            f".cart{{min-height:{vh}px!important}} .land{{height:{vh-60}px!important;min-height:0!important}} "
            ".bar{position:static!important;clip-path:polygon(0 14px,100% 0,100% 100%,0 100%)} .tabs{flex-wrap:wrap!important;overflow:visible!important}")
def main(out, specs):
    for d in ('pdf', 'svg', 'png'): os.makedirs(f'{out}/{d}', exist_ok=True)
    pdfs = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        for spec in specs:
            path, kind = spec.rsplit(':', 1); vw, vh = SIZES[kind]
            name = os.path.splitext(os.path.basename(path))[0]
            ctx = b.new_context(viewport={'width': vw, 'height': vh}, device_scale_factor=2)
            pg = ctx.new_page(); pg.goto('file://' + os.path.abspath(path)); pg.emulate_media(media='screen')
            pg.add_style_tag(content=css(vh)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
            H = pg.evaluate('Math.ceil(Math.max(document.documentElement.scrollHeight,document.body.scrollHeight))')
            pg.evaluate("""H=>{const c=document.querySelector('.cookie');
              if(c){const h=c.offsetHeight;c.style.cssText+=';position:absolute!important;top:'+(H-h-10)+'px!important;bottom:auto!important'}}""", H)
            pg.screenshot(path=f'{out}/png/{name}.png', full_page=True)
            pg.pdf(path=f'{out}/pdf/{name}.pdf', width=f'{vw}px', height=f'{H+1}px', print_background=True,
                   margin=dict(top='0', right='0', bottom='0', left='0'), page_ranges='1')
            subprocess.run(['pdftocairo', '-svg', f'{out}/pdf/{name}.pdf', f'{out}/svg/{name}.svg'], check=True)
            pdfs.append(f'{out}/pdf/{name}.pdf'); print(name, kind, f'{vw}x{H}'); ctx.close()
        b.close()
    if len(pdfs) > 1: subprocess.run(['pdfunite', *pdfs, f'{out}/all-pages.pdf'], check=True)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
