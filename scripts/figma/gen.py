"""Builds Phantom Thieves screens 14-23 as HTML made of separate, Figma-friendly objects.
Coordinates are written in 'display' units of the reference images (2420 px wide for 1440 frames,
1882 px wide for the 1440x1500 home screen) and scaled by K."""
import base64, io, math
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets') + os.sep
HATTY = TTFont(A + 'fonts/p5hatty-1.ttf'); MENU = TTFont(A + 'fonts/Persona5MenuFontPrototype-Regular.ttf')
def _adv(font, text):
    cmap = font.getBestCmap(); hm = font['hmtx']; upm = font['head'].unitsPerEm
    w = 0
    for ch in text:
        g = cmap.get(ord(ch)) or cmap.get(ord('?'))
        w += hm[g][0]
    return w / upm

def uri(path, maxw=None, jpeg=False):
    im = Image.open(path)
    if maxw and im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    if jpeg: im.convert('RGB').save(b, 'JPEG', quality=88); m = 'jpeg'
    else: im.save(b, 'PNG'); m = 'png'
    return f'data:image/{m};base64,' + base64.b64encode(b.getvalue()).decode()

IMG = dict(
    burger=uri(A + 'ui/icon-burger.png', 200), profile=uri(A + 'ui/icon-profile.png', 200), logo=uri(A + 'ui/logo-mask.png', 400),
    star=uri(A + 'figma-img/star-clean.png', 800), hoodie=uri(A + 'products/hoodie-phantom.png', 900),
    hoodie_sm=uri(A + 'products/hoodie-phantom.png', 400), shadow=uri(A + 'figma-img/hoodie-shadow.png', 900),
    tee=uri(A + 'products/tee-skull.png', 500), pose02=uri(A + 'poses/pose-02.png', 700), pose13=uri(A + 'poses/pose-13.png', 400), joker=uri(A + 'party/joker.png', 700),
    photo=uri(A + 'figma-img/photo.jpg', 700, True), hoodie_user=uri(A + 'figma-img/hoodie-user.png', 1016), photo_sm=uri(A + 'figma-img/photo-small.jpg', 200, True))
STAR_AR = 2016 / 2182
F2 = base64.b64encode(open(A + 'fonts/p5hatty-1.ttf', 'rb').read()).decode()
CSS = f"""@font-face{{font-family:'p5hatty';src:url(data:font/ttf;base64,{F2})}}
html,body{{margin:0;background:#222}} .pg{{position:relative;overflow:hidden;background:#000}}
.a{{position:absolute;box-sizing:border-box}} .t{{position:absolute;white-space:nowrap;font-family:'p5hatty';line-height:1.2}}
.sys{{font-family:Arial,Helvetica,sans-serif}} .c{{display:flex;align-items:center;justify-content:center}}"""
POLY = ['4,0 100,6 96,100 0,94', '0,5 98,0 100,93 2,100', '3,0 100,5 97,100 0,95', '0,0 99,6 100,100 1,94']

class S:
    def __init__(s, name, W, H, K):
        s.name, s.W, s.H, s.K, s.h = name, W, H, K, []
    def k(s, v): return round(v * s.K, 2)
    def add(s, x): s.h.append(x); return x
    # ---------- primitives (display units) ----------
    def poly(s, pts, fill, name):
        p = ' '.join(f'{s.k(x)},{s.k(y)}' for x, y in pts)
        return s.add(f'<svg class="a" data-name="{name}" style="left:0;top:0" width="{s.W}" height="{s.H}"><polygon points="{p}" fill="{fill}"/></svg>')
    def box(s, x0, y0, x1, y1, style='', inner='', rot=0, cls='a', name=''):
        return (f'<div class="{cls}" data-name="{name}" style="left:{s.k(x0)}px;top:{s.k(y0)}px;width:{s.k(x1-x0)}px;height:{s.k(y1-y0)}px;'
                f'{f"transform:rotate({rot}deg);" if rot else ""}{style}">{inner}</div>')
    def card(s, x0, y0, x1, y1, r, fill='#fff', rot=0, border=None, name='card', inner=''):
        st = f'background:{fill};border-radius:{s.k(r)}px;' + (f'border:{s.k(border[0])}px {border[2] if len(border)>2 else "solid"} {border[1]};' if border else '')
        return s.add(s.box(x0, y0, x1, y1, st, inner, rot, name=name))
    def img(s, key, x0, y0, x1, y1, rot=0, style='', name=None):
        return s.add(f'<img class="a" alt="{name or key}" src="{IMG[key]}" style="left:{s.k(x0)}px;top:{s.k(y0)}px;width:{s.k(x1-x0)}px;height:{s.k(y1-y0)}px;object-fit:contain;'
                     f'{f"transform:rotate({rot}deg);" if rot else ""}{style}">')
    def star(s, cx, cy, w, rot=0):   # 1x units
        h = w * STAR_AR
        return s.add(f'<img class="a" alt="star" src="{IMG["star"]}" style="left:{cx-w/2:.1f}px;top:{cy-h/2:.1f}px;width:{w}px;height:{h:.1f}px;transform:rotate({rot}deg)">')
    def fs(s, text, width, font=HATTY): return width * s.K / _adv(font, text)
    def txt(s, x, cy, text, w=None, size=None, color='#000', anchor='l', cls='t', style=''):
        size = size * s.K if size else s.fs(text, w)
        hh = size * 1.2; top = s.k(cy) - hh / 2
        if anchor == 'l': pos = f'left:{s.k(x)}px'
        elif anchor == 'c': pos = f'left:{s.k(x) - 600}px;width:1200px;text-align:center'
        else: pos = f'left:{s.k(x) - 1200}px;width:1200px;text-align:right'
        return s.add(f'<div class="{cls}" style="{pos};top:{top:.2f}px;font-size:{size:.2f}px;color:{color};{style}">{text}</div>')
    def title(s, x0, y0, x1, y1, text, rot=0):
        """ransom title as outlined vectors: halo(black) / tile(white) / letters(black)"""
        upm = MENU['head'].unitsPerEm; gs = MENU.getGlyphSet(); cmap = MENU.getBestCmap(); hm = MENU['hmtx']
        ls, ws = 0.05 * upm, 0.12 * upm
        pen = SVGPathPen(gs); x = 0
        for ch in text:
            g = cmap.get(ord(ch))
            if g is None: continue
            tp = TransformPen(pen, (1, 0, 0, -1, x, 0)); gs[g].draw(tp)
            x += hm[g][0] + ls + (ws if ch == ' ' else 0)
        x -= ls; d = pen.getCommands()
        asc, desc = MENU['hhea'].ascent, -MENU['hhea'].descent
        halo = 0.25 * upm; vbw = x + 2 * halo; vbh = asc + desc + 2 * halo
        W = s.k(x1 - x0); H = W * vbh / vbw
        cx, cy = s.k((x0 + x1) / 2), s.k((y0 + y1) / 2)
        vb = f'{-halo:.0f} {-asc - halo:.0f} {vbw:.0f} {vbh:.0f}'
        sw = lambda f: f'stroke-width="{f*upm:.0f}" stroke-linejoin="round"'
        return s.add(f'<svg class="a" data-name="title-{text}" viewBox="{vb}" style="left:{cx-W/2:.1f}px;top:{cy-H/2:.1f}px;width:{W:.1f}px;height:{H:.1f}px;transform:rotate({rot}deg)">'
                     f'<path d="{d}" fill="#000" stroke="#000" {sw(0.5)}/><path d="{d}" fill="#fff" stroke="#fff" {sw(0.2)}/><path d="{d}" fill="#000"/></svg>')
    def btn(s, x0, y0, x1, y1, label, kind='black', slab=(15, 15), sk=0, w=None, color=None, cls='t', slabc='#f00'):
        fill, col = {'black': ('#000', '#fff'), 'grey': ('#D9D9D9', '#000'), 'white': ('#fff', '#000'), 'dgrey': ('#6B6C74', '#2a2a2a'), 'red': ('#f00', '#000')}[kind]
        col = color or col; W, H = s.k(x1 - x0), s.k(y1 - y0)
        pts = lambda dx, dy: ' '.join(f'{float(a)*W/100+dx:.1f},{float(b)*H/100+dy:.1f}' for a, b in (p.split(',') for p in POLY[sk].split()))
        sx, sy = (s.k(slab[0]), s.k(slab[1])) if slab else (0, 0)
        svg = (f'<svg class="a" style="left:0;top:0;overflow:visible" width="{W+sx:.1f}" height="{H+sy:.1f}">'
               + (f'<polygon points="{pts(sx, sy)}" fill="{slabc}"/>' if slab else '') + f'<polygon points="{pts(0, 0)}" fill="{fill}"/></svg>')
        size = s.fs(label, w) if w else H * 0.36
        lab = f'<div class="{cls} c" style="left:0;top:0;width:{W:.1f}px;height:{H:.1f}px;font-size:{size:.2f}px;color:{col};line-height:1">{label}</div>'
        return s.add(s.box(x0, y0, x1, y1, '', svg + lab, name=f'button-{label}'))
    def pill(s, x0, y0, x1, y1, text, fill, color, w=None, border=None, slab=None):
        H = s.k(y1 - y0); size = s.fs(text, w) if w else H * 0.38
        st = f'background:{fill};color:{color};border-radius:999px;font-family:p5hatty;font-size:{size:.2f}px;line-height:1;white-space:nowrap;' + (f'border:{s.k(border[0])}px solid {border[1]};' if border else '')
        if slab: s.add(s.box(x0 + slab[0], y0 + slab[1], x1 + slab[0], y1 + slab[1], 'background:#f00;border-radius:999px', name='slab'))
        return s.add(s.box(x0, y0, x1, y1, st, text, cls='a c', name=f'pill-{text}'))
    def chip(s, cx, cy, d, label, sel=False, dashed=False, w=None):
        r = d / 2; size = s.fs(label, w) if w else s.k(d) * 0.30
        st = f'border-radius:50%;font-family:p5hatty;font-size:{size:.2f}px;line-height:1;'
        if sel: st += f'background:#fff;border:{s.k(6)}px solid #000;'
        elif dashed: st += f'background:#fff;border:{s.k(5)}px dashed #444;color:#666;'
        else: st += 'background:#D9D9D9;'
        return s.add(s.box(cx - r, cy - r, cx + r, cy + r, st, label, cls='a c', name=f'size-{label}'))
    def topbar(s, burger=(40, 19, 94, 55), logo=(662, 16, 776, 58), prof=(1362, 19, 1399, 56), show_prof=True):
        K = s.K; s.K = 1
        s.img('burger', *burger, name='burger'); s.img('logo', *logo, name='logo')
        if show_prof: s.img('profile', *prof, name='profile')
        s.K = K
    def stars(s, y=0):
        s.star(85, 865 + y, 430); s.star(1360, 860 + y, 410)
    def html(s):
        return f'<div class="pg" data-name="{s.name}" style="width:{s.W}px;height:{s.H}px">{"".join(s.h)}</div>'

K = 1440 / 2420

def onb_bg(s):
    s.poly([(0, 1208), (2420, 935), (2420, 962), (0, 1235)], '#fff', 'stripe')
    s.poly([(0, 1235), (2420, 962), (2420, 1512), (0, 1512)], '#f00', 'red')

def steps(s, n, label, lx1):
    s.pill(135, 180, lx1, 262, label, '#fff', '#000', w=(lx1 - 135) * 0.64)
    xs = [(360, 510), (525, 675), (690, 840)] if n == 1 else [(367, 517), (532, 682), (697, 847)]
    y0, y1 = (207, 232) if n == 1 else (204, 229)
    for i, (a, b) in enumerate(xs):
        s.card(a, y0, b, y1, 30, '#f00' if i < n else '#222', border=(5, '#fff'), name=f'step-bar-{i+1}')

def S14():
    s = S('14_Onboarding_Style', 1440, 900, K); s.topbar(); onb_bg(s); s.stars()
    steps(s, 1, 'Step 1 of 3', 335)
    s.btn(1820, 172, 2020, 250, 'Skip', 'grey', w=55, sk=3); s.btn(2040, 168, 2265, 255, 'Next', 'white', w=68, sk=1)
    s.title(140, 330, 1195, 497, 'Pick your vibe', -3)
    s.txt(157, 552, 'Choose what we show you first. You can change it later.', w=782, color='#fff')
    def cardc(x0, y0, x1, y1, rot, key, ix, nm, desc, nx, ny, dy, sel=False, extra=None):
        inner_items = []
        s.card(x0, y0, x1, y1, 70, '#fff', rot, (14, '#f00') if sel else None, name=f'card-{nm}')
    cardc(165, 635, 790, 1222, -2, 'hoodie', None, 'Streetwear', '', 0, 0, 0, True)
    s.img('hoodie_sm', 335, 690, 625, 1000, -2, name='hoodie'); s.pill(590, 665, 740, 735, 'Selected', '#000', '#fff', w=92)
    s.txt(483, 1053, 'Streetwear', w=222, anchor='c', style='transform:rotate(-2deg)'); s.txt(485, 1115, 'Hoodies, tees, heavy fabrics', w=330, color='#444', anchor='c', style='transform:rotate(-2deg)')
    cardc(860, 627, 1490, 1228, 1.2, 'tee', None, 'Graphic tees', '', 0, 0, 0)
    s.img('tee', 1015, 675, 1340, 985, 1.2, name='skull-tee'); s.txt(1170, 1040, 'Graphic tees', w=255, anchor='c', style='transform:rotate(1.2deg)'); s.txt(1170, 1103, 'Prints, skulls, bold logos', w=277, color='#444', anchor='c', style='transform:rotate(1.2deg)')
    cardc(1555, 628, 2185, 1225, -1, 'star', None, 'Accessories', '', 0, 0, 0)
    s.add(f'<img class="a" alt="star-icon" src="{IMG["star"]}" style="left:{s.k(1712)}px;top:{s.k(690)}px;width:{s.k(305)}px;height:{s.k(305)*STAR_AR:.1f}px;transform:rotate(-8deg)">')
    s.txt(1872, 1040, 'Accessories', w=235, anchor='c', style='transform:rotate(-1deg)'); s.txt(1872, 1102, 'Stickers, pins, small drops', w=300, color='#444', anchor='c', style='transform:rotate(-1deg)')
    return s

def size_card(s, err=False):
    y1 = 1455 if err else 1255
    s.card(130, 485, 1215, y1, 75, '#fff', -1.1, name='size-card')
    o = 140 if err else 0
    if err:
        s.card(195, 542, 1135, 662, 40, '#000', -0.5, (6, '#f00'), name='error-banner')
        s.pill(233, 588, 328, 628, 'Error', '#f00', '#000', w=62); s.txt(346, 601, 'That height doesn’t look right.', w=354, color='#fff')
    s.txt(198, 586 + o, 'Tell us your size', w=315)
    s.txt(198, 659 + o, 'The try-on uses this to suggest a size.', w=447, color='#444')
    s.txt(200, 741 + o, 'Height (cm)', w=131, color='#555')
    s.card(203, 760 + o, 1140, 870 + o, 22, '#F0F0F0', -0.3, (6, '#A00000' if err else '#000'), name='input-height')
    s.txt(232, 822 + o, '25' if err else '175', size=38, cls='t sys')
    yo = 0
    if err: s.txt(200, 1042, '! Enter a height between 120 and 220 cm', w=483, color='#B00000'); yo = 58
    s.txt(202, 922 + o + yo, 'Usual size', w=114, color='#555')
    cy = 1001 + o + yo
    for cx, l, sel, dy in [(254, 'S', 0, 2), (372, 'M', 1, 0), (489, 'L', 0, -3), (607, 'XL', 0, -5)]: s.chip(cx, cy + dy, 100, l, sel)
    by = 1095 + o + yo
    if err:
        s.btn(213, by, 507, by + 83, 'Fix height', 'black', (17, 17), w=140, sk=1); s.btn(545, by - 3, 752, by + 73, 'Back', 'grey', (17, 17), w=66)
    else:
        s.btn(208, by, 433, by + 83, 'Next', 'black', (17, 17), w=68, sk=1); s.btn(470, by - 2, 680, by + 75, 'Back', 'grey', (17, 17), w=66)
        s.pill(715, 1105, 982, 1165, 'Preview error (demo)', '#D9D9D9', '#000', w=213)

def photo_frame(s):
    # outer frame 341x601 at 1x, centre (1104.75, 444.75), rotated 3deg, black shadow offset 9px
    cx, cy, W, H = 1104.75, 444.75, 341, 601
    s.add(f'<div class="a" data-name="photo-frame" style="left:{cx-W/2}px;top:{cy-H/2}px;width:{W}px;height:{H}px;transform:rotate(3deg)">'
          f'<div class="a" data-name="shadow" style="left:9px;top:9px;width:{W}px;height:{H}px;background:#000"></div>'
          f'<div class="a" data-name="frame" style="left:0;top:0;width:{W}px;height:{H}px;background:#fff"></div>'
          f'<img class="a" alt="model-photo" src="{IMG["photo"]}" style="left:5.5px;top:5.5px;width:{W-11}px;height:{H-11}px;object-fit:cover"></div>')

def S15(err=False):
    s = S('16_Onboarding_Size_Error' if err else '15_Onboarding_Size', 1440, 900, K); s.topbar(); onb_bg(s); s.stars()
    steps(s, 2, 'Step 2 of 3', 342)
    s.btn(2067, 170, 2265, 247, 'Skip', 'grey', w=55, sk=3)
    s.title(138, 338, 852, 480, 'Your size', -3)
    size_card(s, err); photo_frame(s)
    return s

def S17():
    s = S('17_Onboarding_Privacy_Consent', 1440, 900, K); s.topbar(); onb_bg(s); s.stars()
    steps(s, 3, 'Step 3 of 3', 342); s.btn(2067, 170, 2265, 247, 'Skip', 'grey', w=55, sk=3)
    s.title(140, 288, 1722, 467, 'Your photos stay yours', -4.5)
    cards = [((165, 470, 790, 845), -1.3, (248, 567), '1', 'Deleted after use', 310, ['Photos are removed when your try-on session', 'ends.'], 528, 655, (718, 770)),
             ((862, 472, 1487, 843), 1.0, (951, 557), '2', 'Camera on tap only', 340, ['We never open your camera unless you press', 'the button.'], 517, 650, (718, 762)),
             ((1557, 470, 2182, 842), -1.0, (1644, 565), '3', 'Never shared', 230, ['Your photos are not sold or shown to other', 'people.'], 503, 655, (720, 768))]
    for (x0, y0, x1, y1), rot, (cx, cy), n, t, tw, desc, dw, ty, dys in cards:
        s.card(x0, y0, x1, y1, 75, '#fff', rot, name=f'card-{t}')
        s.chip_n = s.add(s.box(cx - 39, cy - 40, cx + 39, cy + 40, f'background:#000;border-radius:50%;color:#fff;font-family:p5hatty;font-size:{s.k(34):.1f}px;line-height:1', n, cls='a c', name=f'number-{n}'))
        s.txt(x0 + 50, ty, t, w=tw, style=f'transform:rotate({rot}deg)')
        dsz = s.fs(desc[0], dw) / s.K
        for line, dy in zip(desc, dys): s.txt(x0 + 52, dy, line, size=dsz, color='#444', style=f'transform:rotate({rot}deg)')
    s.pill(168, 890, 802, 978, '', '#fff', '#000')
    s.add(s.box(208, 912, 252, 956, 'background:#f00;border-radius:6px', '<svg class="a" style="left:0;top:0" width="26" height="26" viewBox="0 0 26 26"><path d="M6 13 L11 19 L21 7" stroke="#000" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', name='checkbox'))
    s.txt(282, 930, 'I agree to photo processing for try-on', w=490)
    s.btn(190, 1022, 625, 1098, 'Start my first try-on', 'black', (-5, 18), w=298)
    s.btn(648, 1018, 855, 1095, 'Back', 'grey', (17, 17), w=66, sk=1)
    return s

KH = 1440 / 1882
def S18():
    s = S('18_Home', 1440, 1500, KH)
    s.topbar((40, 18, 95, 57), (662, 15, 778, 60), (1362, 19, 1400, 57))
    s.poly([(985, 100), (1010, 100), (820, 935), (790, 935)], '#fff', 'stripe')
    s.poly([(1005, 100), (1882, 100), (1882, 935), (817, 935)], '#f00', 'red')
    s.img('hoodie_user', 965, 140, 1700, 920, name='hoodie-hero')
    s.title(100, 222, 975, 432, 'New drop', -5)
    s.txt(130, 488, 'Phantom Thief Hoodie', w=417, color='#fff'); s.txt(130, 580, '18 900 ₸', w=248, color='#fff')
    s.pill(130, 662, 352, 722, 'Limited · 120 left', '#fff', '#000', w=175)
    s.btn(132, 758, 350, 822, 'Try it on', 'white', (12, 14), w=95, sk=1); s.btn(367, 760, 523, 822, 'View', 'grey', (12, 14), w=45, sk=3)
    s.star(60, 1440, 300); s.star(1395, 1395, 330)
    s.card(105, 995, 940, 1262, 70, '#fff', -1, name='card-continue')
    s.add(s.box(138, 1037, 255, 1232, f'border:{s.k(4)}px solid #000;border-radius:{s.k(12)}px;overflow:hidden;background:#000', f'<img class="a" alt="saved-look" src="{IMG["photo_sm"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover">', rot=-1, name='look-thumb'))
    s.txt(280, 1058, 'Continue where you left off', w=330, style='transform:rotate(-1deg)')
    s.txt(281, 1103, 'Phantom Thief Hoodie · size M · saved 11.12.2026', w=442, color='#444', style='transform:rotate(-1deg)')
    s.btn(288, 1143, 512, 1205, 'Open look', 'black', (12, 14), w=105, sk=1)
    s.card(995, 990, 1672, 1268, 55, '#000', 0.6, (5, '#fff'), name='card-try-from-home')
    s.txt(1040, 1050, 'Try on from home', w=222, color='#fff'); s.txt(1040, 1105, 'Upload a photo and see your size before you buy.', w=445, color='#fff')
    s.btn(1040, 1140, 1297, 1208, 'Start try-on', 'white', (12, 14), w=135, sk=1)
    s.title(100, 1362, 660, 1455, 'Trending now', -3)
    for (x0, y0, x1, y1), rot, key, box, nm, nw, pr, pw in [((100, 1455, 615, 1930), -1.2, 'hoodie_sm', (215, 1490, 505, 1795), 'Phantom Thief Hoodie', 258, '18 900 ₸', 128),
                                                         ((670, 1455, 1185, 1935), 1.0, 'tee', (768, 1493, 1088, 1795), 'Skull Tee', 105, '9 500 ₸', 118),
                                                         ((1238, 1455, 1748, 1935), -0.6, 'star', (1335, 1500, 1625, 1770), 'Star Sticker Pack', 210, '2 500 ₸', 118)]:
        s.card(x0, y0, x1, y1, 70, '#fff', rot, name=f'product-{nm}')
        if key == 'star': s.add(f'<img class="a" alt="star-sticker" src="{IMG["star"]}" style="left:{s.k(box[0])}px;top:{s.k(box[1])}px;width:{s.k(box[2]-box[0])}px;height:{s.k(box[3]-box[1])}px;object-fit:contain;transform:rotate(-8deg)">')
        else: s.img(key, *box, rot, name=nm)
        cx = (x0 + x1) / 2
        s.txt(cx, 1820, nm, w=nw, anchor='c', style=f'transform:rotate({rot}deg)'); s.txt(cx, 1870, pr, w=pw, anchor='c', style=f'transform:rotate({rot}deg)')
    return s

def prod_bg(s):
    s.poly([(1433, 128), (1458, 128), (1282, 1512), (1257, 1512)], '#fff', 'stripe')
    s.poly([(1458, 128), (2420, 128), (2420, 1512), (1280, 1512)], '#f00', 'red')
    s.card(138, 170, 1250, 1275, 72, '#f00', 0, (8, '#fff'), name='product-photo-card')
    s.pill(183, 217, 292, 290, 'New', '#fff', '#000', w=44, border=(5, '#000'))
    s.add(f'<img class="a" alt="hoodie" src="{IMG["hoodie_user"]}" style="left:175.5px;top:170px;width:508px;height:540px">')

def info_card(s, sold=False):
    y1 = 1000 if sold else 862
    s.card(1385, 165, 2290, y1, 70, '#fff', 0.7, name='info-card')
    o = 0
    if sold:
        s.card(1445, 207, 2238, 325, 40, '#000', 0.7, (6, '#f00'), name='error-banner')
        s.pill(1483, 240, 1575, 280, 'Error', '#f00', '#000', w=60); s.txt(1593, 263, 'Size XL is sold out. Try M or L, or get notified.', w=545, color='#fff', style='transform:rotate(0.7deg)')
        o = 133
    s.txt(1442, 247 + o, 'Phantom Thief Hoodie', w=485, style='transform:rotate(0.7deg)')
    s.txt(1442, 352 + o, '18 900 ₸', w=275, style='transform:rotate(0.7deg)')
    s.pill(1438, 430 + o, 1688, 500 + o, 'In stock · 120 left', '#000', '#fff', w=190)
    s.txt(1437, 545 + o, 'Size ·', w=62, color='#555'); s.txt(1510, 546 + o, 'Size guide', w=115, style='text-decoration:underline')
    cy = 625 + o
    if sold:
        for cx, l, dy in [(1486, 'S', 0), (1603, 'M', 2), (1720, 'L', 4)]: s.chip(cx, cy + dy, 100, l)
        s.chip(1838, cy + 7, 100, 'XL', dashed=True)
        s.btn(1435, 840, 1732, 930, 'Notify me', 'black', (15, 15), w=140, sk=1)
        s.btn(1755, 843, 2122, 940, 'Add to cart', 'dgrey', (15, 15), w=210, cls='t sys', sk=3)
    else:
        for cx, l, sel, dy in [(1486, 'S', 0, 0), (1603, 'M', 1, 2), (1720, 'L', 0, 4), (1838, 'XL', 0, 7)]: s.chip(cx, cy + dy, 100, l, sel)
        s.btn(1435, 705, 1762, 797, 'Add to cart', 'black', (15, 15), w=168, sk=1)
        s.btn(1780, 715, 2040, 800, 'Try it on', 'grey', (15, 15), w=113, sk=3)
    fy = 1020 if sold else 885
    s.card(1388, fy, 2285, fy + 220, 70, '#fff', -0.5, name='fit-reviews')
    s.txt(1427, fy + 63, 'Fit reviews', w=141)
    s.txt(1428, fy + 117, 'Height 178 cm · size M · fits true · 08.12.2026', w=544, color='#444', style='transform:rotate(-0.5deg)')
    s.txt(1428, fy + 162, 'Height 165 cm · size S · slightly long · 02.12.2026', w=576, color='#444', style='transform:rotate(-0.5deg)')

def S19():
    s = S('19_Offer_Product', 1440, 900, K); s.topbar(); prod_bg(s); s.stars(); info_card(s); return s

def S21():
    s = S('21_Offer_SoldOut_Error', 1440, 900, K); s.topbar(); prod_bg(s); s.stars(); info_card(s, True); return s

def S20():
    s = S('20_Offer_Cart_Success', 1440, 900, K); s.topbar(); prod_bg(s); s.stars(); info_card(s)
    s.pill(140, 1345, 405, 1437, 'Added to cart', '#fff', '#000', w=166, border=(5, '#000'), slab=(12, 14))
    s.add(f'<div class="a" data-name="dim" style="left:0;top:0;width:1440px;height:900px;background:rgba(0,0,0,0.7)"></div>')
    s.card(1622, 0, 2420, 1512, 0, '#fff', name='cart-drawer')
    s.txt(1680, 205, 'Cart (1)', w=168)
    s.card(1682, 290, 2360, 490, 40, '#fff', 0, (6, '#000'), name='cart-item')
    s.img('hoodie_sm', 1708, 312, 1858, 467, name='hoodie-thumb')
    s.txt(1883, 337, 'Phantom Thief', w=203); s.txt(1883, 392, 'Hoodie', w=95); s.txt(1883, 442, 'Size M · 1 pc', w=146, color='#555')
    s.txt(2328, 387, '18 900 ₸', w=138, anchor='r')
    s.txt(1680, 556, 'Total', w=93); s.txt(2358, 556, '18 900 ₸', w=158, anchor='r')
    s.btn(1683, 633, 1973, 717, 'Checkout', 'black', (15, 17), w=135, sk=1)
    s.btn(1995, 635, 2322, 713, 'Keep shopping', 'grey', (15, 17), w=185, sk=3)
    return s

def S22():
    s = S('22_Checkout_OrderPlaced_Success', 1440, 900, K); s.topbar(); s.stars()
    s.card(515, 258, 1903, 930, 70, '#fff', -1, name='order-card')
    s.title(718, 296, 1690, 522, 'Order placed', -6)
    s.txt(1208, 557, 'Order № 24-0318 · 12.12.2026', w=475, anchor='c', style='transform:rotate(-1deg)')
    s.txt(1208, 615, 'Phantom Thief Hoodie · size M · 18 900 ₸', w=535, color='#444', anchor='c', style='transform:rotate(-1deg)')
    s.txt(1208, 667, 'Delivery to Almaty by 15.12.2026', w=427, color='#444', anchor='c', style='transform:rotate(-1deg)')
    s.btn(840, 745, 1190, 828, 'Back to home', 'black', (17, 17), w=193, sk=1)
    s.btn(1210, 742, 1568, 818, 'Try another look', 'grey', (17, 17), w=212, sk=3)
    return s

def S23():
    s = S('23_Profile_Privacy', 1440, 900, K); s.topbar()
    s.poly([(822, 128), (2420, 128), (2420, 1512), (680, 1512)], '#f00', 'red'); s.stars()
    s.add(s.box(130, 180, 678, 640, f'background:#fff;border-radius:{s.k(70)}px',
                f'<div class="a" data-name="portrait" style="left:{s.k(35)}px;top:{s.k(35)}px;width:{s.k(473)}px;height:{s.k(248)}px;background:#000;border-radius:{s.k(40)}px;overflow:hidden"><img class="a" alt="joker-portrait" src="{IMG["joker"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:50% 0"></div>', rot=-2, name='profile-card'))
    s.txt(173, 515, 'Amankhan B.', w=257, style='transform:rotate(-2deg)'); s.txt(173, 577, 'Member since 11.12.2026', w=279, color='#555', style='transform:rotate(-2deg)')
    s.btn(135, 670, 450, 757, 'New try-on', 'white', (17, 17), w=155, sk=1)
    s.title(805, 183, 1263, 287, 'Saved looks', -4); s.title(1290, 188, 1578, 270, 'Account', -2); s.title(1612, 183, 1912, 272, 'Privacy', -3)
    s.card(805, 320, 2290, 1130, 75, '#fff', -0.5, name='privacy-card')
    s.txt(863, 413, 'Privacy centre', w=305)
    rows = [(522, 'Camera access', 225, 573, 'Only used when you press Use camera.', 443, 'on'),
            (683, 'Delete photos after every session', 518, 735, 'Your try-on photos are removed when you finish.', 563, 'always'),
            (845, 'Save my body measurements', 433, 896, 'Keeps height and size for faster try-ons.', 478, 'off')]
    for ty, t, tw, dy, d, dw, kind in rows:
        s.txt(865, ty, t, w=tw); s.txt(865, dy, d, w=dw, color='#555')
        if kind == 'on':
            s.add(s.box(2108, 505, 2222, 567, f'background:#000;border-radius:999px', f'<div class="a" style="left:{s.k(70)}px;top:{s.k(13)}px;width:{s.k(36)}px;height:{s.k(36)}px;border-radius:50%;background:#fff"></div>', name='toggle-on'))
        elif kind == 'off':
            s.add(s.box(2112, 830, 2225, 888, f'background:#D9D9D9;border:{s.k(5)}px solid #000;border-radius:999px', f'<div class="a" style="left:{s.k(6)}px;top:{s.k(5)}px;width:{s.k(38)}px;height:{s.k(38)}px;border-radius:50%;background:#fff;border:{s.k(4)}px solid #000"></div>', name='toggle-off'))
        else: s.pill(2057, 665, 2223, 730, 'Always on', '#000', '#fff', w=105)
    for y in (619, 782, 944): s.card(866, y, 2224, y + 4, 2, '#D0D0D0', -0.3, name='divider')
    s.btn(873, 993, 1250, 1067, 'Delete all my data', 'grey', (17, 17), w=235, color='#C00000', sk=3)
    s.txt(1288, 1032, 'Last data check · 12.12.2026', w=305, color='#555')
    return s

SCREENS = [S14, lambda: S15(False), lambda: S15(True), S17, S18, S19, S20, S21, S22, S23]
def page(list_):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(x.html() for x in list_) + '</body></html>'
