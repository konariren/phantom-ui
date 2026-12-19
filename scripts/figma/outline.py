import json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os
_A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'fonts')
H = TTFont(os.path.join(_A, 'p5hatty-1.ttf'))
_DV = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
DV = TTFont(_DV) if os.path.exists(_DV) else H  # fallback for glyphs p5hatty lacks (₸ · … ✓ №)
def prep(f):
    return dict(gs=f.getGlyphSet(), cmap=f.getBestCmap(), hm=f['hmtx'], upm=f['head'].unitsPerEm, asc=f['hhea'].ascent, desc=-f['hhea'].descent)
FH, FD = prep(H), prep(DV)
def glyph(ch):
    o = ord(ch)
    if o in FH['cmap']: return FH, FH['cmap'][o], 1.0
    if o in FD['cmap']: return FD, FD['cmap'][o], 0.92
    return FH, FH['cmap'].get(ord('?')), 1.0
def line_adv(text, fs, ls):
    w = 0
    for ch in text:
        F, g, k = glyph(ch); w += F['hm'][g][0] * fs * k / F['upm'] + ls
    return w - (ls if text else 0)
def text_path(t):
    tid, chars, fs, col, align, w, h, lh, ls, und, fid = t
    if lh < 0: lh = -lh / 100 * fs
    if lh == 0: lh = fs * 1.2
    asc = FH['asc'] / FH['upm'] * fs; desc = FH['desc'] / FH['upm'] * fs
    lines = chars.split('\n'); out = []; extra = []
    for li, line in enumerate(lines):
        base = li * lh + (lh - (asc + desc)) / 2 + asc
        adv = line_adv(line, fs, ls)
        x = 0 if align == 'L' else ((w - adv) / 2 if align == 'C' else w - adv)
        x0 = x
        for ch in line:
            F, g, k = glyph(ch); s = fs * k / F['upm']
            if ch != ' ' and g is not None:
                pen = SVGPathPen(F['gs'], ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
                F['gs'][g].draw(TransformPen(pen, (s, 0, 0, -s, x, base)))
                d = pen.getCommands()
                if d: out.append(d)
            x += F['hm'][g][0] * s + ls
        if und: extra.append(f'M{x0:.2f} {base+0.12*fs:.2f}h{adv:.2f}v{0.07*fs:.2f}h{-adv:.2f}z')
    r, g_, b, a = col
    fill = '#%02x%02x%02x' % (round(r*255), round(g_*255), round(b*255))
    return f'<g id="T{tid.replace(":", "_")}"><path d="{"".join(out + extra)}" fill="{fill}"{f" fill-opacity=\"{a}\"" if a < 1 else ""}/></g>'
def frame_svgs(rows):
    by = {}
    for t in rows: by.setdefault(t[10], []).append(t)
    res = {}
    for fid, ts in by.items():
        body = ''.join(text_path(t) for t in ts)
        res[fid] = f'<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="2000" viewBox="0 0 2000 2000">{body}</svg>'
    return res
if __name__ == '__main__':
    rows = []
    for f in sys.argv[2:]: rows += json.load(open(f))
    svgs = frame_svgs(rows)
    for fid, s in svgs.items(): open(f'{sys.argv[1]}/{fid.replace(":", "_")}.svg', 'w').write(s)
    print(len(rows), 'texts', len(svgs), 'svgs', max(len(s) for s in svgs.values()) // 1024, 'KB max')
