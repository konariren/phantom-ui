"""Phone versions (390 wide) of screens 14-31, matching the existing phone screens."""
from gen import S, IMG, STAR_AR, page, CSS
import gen

W = 390
def M(name, H=844):
    s = S(name, W, H, 1); return s

def top(s, prof=True, chip=False):
    s.img('burger', 16, 14, 58, 46, name='burger'); s.img('logo', 146, 12, 241, 48, name='logo')
    if chip: s.pill(300, 16, 374, 44, 'Sing In', '#C94A4A', '#000', w=48)
    elif prof: s.img('profile', 342, 16, 372, 46, name='profile')

def bg_main(s, y0=488, y1=370):
    s.poly([(0, y0), (W, y1), (W, y1 + 12), (0, y0 + 12)], '#fff', 'stripe')
    s.poly([(0, y0 + 12), (W, y1 + 12), (W, s.H), (0, s.H)], '#f00', 'red')

def bg_prof(s): s.poly([(0, 150), (W, 120), (W, s.H), (0, s.H)], '#f00', 'red')

def stars(s, y=None):
    y = s.H if y is None else y
    s.star(18, y - 50, 230); s.star(345, y - 70, 270, 6)

def steps(s, n):
    s.pill(16, 62, 104, 92, f'Step {n} of 3', '#fff', '#000', w=62)
    for i in range(3):
        x = 114 + i * 62
        s.card(x, 72, x + 54, 82, 20, '#f00' if i < n else '#222', border=(2.5, '#fff'), name=f'step-bar-{i+1}')

def b(s, x0, y0, x1, y1, label, kind='black', fs=15, slab=(7, 7), sk=0, color=None, slabc='#f00', cls='t'):
    return s.btn(x0, y0, x1, y1, label, kind, slab, sk, w=None, color=color, cls=cls, slabc=slabc) if False else _b(s, x0, y0, x1, y1, label, kind, fs, slab, sk, color, slabc, cls)

def _b(s, x0, y0, x1, y1, label, kind, fs, slab, sk, color, slabc, cls):
    width = gen._adv(gen.HATTY, label) * fs
    return s.btn(x0, y0, x1, y1, label, kind, slab, sk, w=width, color=color, cls=cls, slabc=slabc)

def T(s, x, cy, text, fs=13, color='#000', anchor='l', rot=0, cls='t', style=''):
    return s.txt(x, cy, text, size=fs, color=color, anchor=anchor, cls=cls, style=(f'transform:rotate({rot}deg);' if rot else '') + style)

def frame_photo(s, cx, cy, w, h, rot=3, shadow=6, key='photo'):
    s.add(f'<div class="a" data-name="photo-frame" style="left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
          f'<div class="a" style="left:{shadow}px;top:{shadow}px;width:{w}px;height:{h}px;background:#000"></div>'
          f'<div class="a" style="left:0;top:0;width:{w}px;height:{h}px;background:#fff"></div>'
          f'<img class="a" alt="model-photo" src="{IMG[key]}" style="left:4px;top:4px;width:{w-8}px;height:{h-8}px;object-fit:cover"></div>')

def field(s, x, y, w, label, value, err=False):
    T(s, x, y, label, 11, '#555')
    s.card(x, y + 10, x + w, y + 52, 14, '#F0F0F0', 0, (3, '#A00000' if err else '#000'), name=f'input-{label}')
    T(s, x + 14, y + 31, value, 16, cls='t sys')

def error_banner(s, x0, y0, x1, y1, text, fs=12):
    s.card(x0, y0, x1, y1, 22, '#000', 0, (3, '#f00'), name='error-banner')
    s.pill(x0 + 12, (y0 + y1) / 2 - 11, x0 + 62, (y0 + y1) / 2 + 11, 'Error', '#f00', '#000', w=30)
    T(s, x0 + 72, (y0 + y1) / 2, text, fs, '#fff')

def chips(s, x, cy, sel='M', dashed=None, d=46):
    for i, l in enumerate(['S', 'M', 'L', 'XL']):
        s.chip(x + d / 2 + i * (d + 10), cy + (i % 2) * 2, d, l, sel == l, dashed == l)

# ---------------- onboarding ----------------
def m14():
    s = M('M14_Onboarding_Style'); bg_main(s, 560, 470); top(s); stars(s); steps(s, 1)
    s.title(14, 104, 300, 164, 'Pick your vibe', -3)
    T(s, 18, 182, 'Choose what we show you first.', 14, '#fff'); T(s, 18, 202, 'You can change it later.', 14, '#fff')
    items = [('hoodie_sm', 'Streetwear', 'Hoodies, tees, heavy fabrics', True, -1.5), ('tee', 'Graphic tees', 'Prints, skulls, bold logos', False, 1.2), (None, 'Accessories', 'Stickers, pins, small drops', False, -1)]
    for i, (k, t, d, sel, r) in enumerate(items):
        y = 228 + i * 112
        s.card(16, y, 374, y + 98, 28, '#fff', r, (5, '#f00') if sel else None, name=f'card-{t}')
        if k: s.img(k, 28, y + 8, 110, y + 90, r, name=t)
        else: s.add(f'<img class="a" alt="star-icon" src="{IMG["star"]}" style="left:34px;top:{y+12}px;width:76px;height:{76*STAR_AR:.0f}px;transform:rotate(-8deg)">')
        T(s, 128, y + 38, t, 18, rot=r); T(s, 128, y + 64, d, 12, '#555', rot=r)
        if sel: s.pill(290, y + 12, 360, y + 36, 'Selected', '#000', '#fff', w=48)
    b(s, 16, 640, 130, 684, 'Skip', 'grey', sk=3); b(s, 150, 636, 300, 688, 'Next', 'white', 17, sk=1)
    return s

def size_card(s, err=False):
    y0 = 300; h = 470 if err else 380
    s.card(16, y0, 374, y0 + h, 32, '#fff', -1, name='size-card')
    o = 0
    if err:
        error_banner(s, 30, y0 + 22, 360, y0 + 70, 'That height doesn’t look right.'); o = 62
    T(s, 32, y0 + 40 + o, 'Tell us your size', 20)
    T(s, 32, y0 + 70 + o, 'The try-on uses this to suggest a size.', 12, '#444')
    field(s, 32, y0 + 98 + o, 326, 'Height (cm)', '25' if err else '175', err)
    yy = y0 + 172 + o
    if err: T(s, 32, yy - 8, '! Enter a height between 120 and 220 cm', 12, '#B00000'); yy += 18
    T(s, 32, yy, 'Usual size', 11, '#555'); chips(s, 32, yy + 38)
    by = yy + 86
    if err: b(s, 32, by, 182, by + 46, 'Fix height', 'black', sk=1); b(s, 200, by, 300, by + 44, 'Back', 'grey', sk=3)
    else:
        b(s, 32, by, 142, by + 46, 'Next', 'black', 16, sk=1); b(s, 162, by, 262, by + 44, 'Back', 'grey', sk=3)
        s.pill(32, by + 62, 190, by + 90, 'Preview error (demo)', '#D9D9D9', '#000', w=124)

def m15(err=False):
    s = M('M16_Onboarding_Size_Error' if err else 'M15_Onboarding_Size', 900 if err else 844); bg_main(s, 600, 500); top(s); stars(s); steps(s, 2)
    s.title(14, 110, 230, 170, 'Your size', -3)
    frame_photo(s, 300, 190, 120, 210, 4, 5)
    size_card(s, err)
    return s

def m17():
    s = M('M17_Onboarding_Privacy_Consent'); bg_main(s, 600, 500); top(s); stars(s); steps(s, 3)
    s.title(14, 102, 260, 160, 'Your photos', -4); s.title(60, 150, 300, 208, 'stay yours', -3)
    rows = [('1', 'Deleted after use', 'Photos are removed when the session ends.', -1.2), ('2', 'Camera on tap only', 'We never open it unless you press the button.', 1), ('3', 'Never shared', 'Not sold, not shown to other people.', -1)]
    for i, (n, t, d, r) in enumerate(rows):
        y = 228 + i * 96
        s.card(16, y, 374, y + 84, 26, '#fff', r, name=f'card-{t}')
        s.add(s.box(30, y + 22, 70, y + 62, 'background:#000;border-radius:50%;color:#fff;font-family:p5hatty;font-size:18px;line-height:1', n, cls='a c', name=f'number-{n}'))
        T(s, 84, y + 32, t, 17, rot=r); T(s, 84, y + 58, d, 12, '#444', rot=r)
    s.pill(16, 532, 374, 576, '', '#fff', '#000')
    s.add(s.box(30, 542, 54, 566, 'background:#f00;border-radius:5px', '<svg class="a" style="left:0;top:0" width="24" height="24" viewBox="0 0 26 26"><path d="M6 13 L11 19 L21 7" stroke="#000" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>', name='checkbox'))
    T(s, 66, 554, 'I agree to photo processing for try-on', 13)
    b(s, 16, 610, 236, 656, 'Start my first try-on', 'white', 15, sk=1); b(s, 254, 612, 354, 654, 'Back', 'grey', sk=3)
    b(s, 290, 112, 374, 146, 'Skip', 'grey', 13, (6, 6), sk=3)
    return s

# ---------------- shop ----------------
def m18():
    s = M('M18_Home', 1500); top(s)
    s.poly([(150, 60), (162, 60), (80, 420), (68, 420)], '#fff', 'stripe')
    s.poly([(162, 60), (W, 60), (W, 420), (80, 420)], '#f00', 'red')
    s.img('hoodie_user', 186, 76, 390, 296, name='hoodie-hero')
    s.title(10, 88, 230, 170, 'New drop', -5)
    T(s, 16, 200, 'Phantom Thief Hoodie', 14, '#fff'); T(s, 16, 234, '18 900 ₸', 26, '#fff')
    s.pill(16, 262, 140, 288, 'Limited · 120 left', '#fff', '#000', w=92)
    b(s, 16, 310, 120, 350, 'Try it on', 'white', 14, sk=1); b(s, 134, 312, 214, 350, 'View', 'grey', 14, sk=3)
    s.card(16, 450, 374, 570, 28, '#fff', -1, name='card-continue')
    s.add(s.box(30, 462, 86, 558, 'border:3px solid #000;border-radius:8px;overflow:hidden;background:#000', f'<img class="a" alt="saved-look" src="{IMG["photo_sm"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover">', rot=-1, name='look-thumb'))
    T(s, 100, 480, 'Continue where you left off', 15, rot=-1); T(s, 100, 504, 'Hoodie · size M · saved 11.12.2026', 11, '#444', rot=-1)
    b(s, 100, 520, 210, 556, 'Open look', 'black', 13, (6, 6), sk=1)
    s.card(16, 592, 374, 712, 28, '#000', 0.8, (3, '#fff'), name='card-try-from-home')
    T(s, 34, 620, 'Try on from home', 17, '#fff'); T(s, 34, 646, 'Upload a photo and see your size first.', 12, '#fff')
    b(s, 34, 664, 160, 700, 'Start try-on', 'white', 13, (6, 6), sk=1)
    s.title(10, 740, 250, 800, 'Trending now', -3)
    s.star(18, 1450, 230); s.star(350, 1430, 270, 6)
    prods = [(16, 820, 'hoodie_sm', 'Phantom Thief Hoodie', '18 900 ₸', -1.2), (200, 820, 'tee', 'Skull Tee', '9 500 ₸', 1.0), (16, 1100, 'star', 'Star Sticker Pack', '2 500 ₸', 0.8)]
    for x, y, k, n, p, r in prods:
        s.card(x, y, x + 174, y + 250, 28, '#fff', r, name=f'product-{n}')
        if k == 'star': s.add(f'<img class="a" alt="star-sticker" src="{IMG["star"]}" style="left:{x+30}px;top:{y+20}px;width:114px;height:{114*STAR_AR:.0f}px;transform:rotate(-8deg)">')
        else: s.img(k, x + 14, y + 14, x + 160, y + 160, r, name=n)
        T(s, x + 87, y + 186, n, 12, anchor='c', rot=r); T(s, x + 87, y + 214, p, 18, anchor='c', rot=r)
    s.card(200, 1100, 374, 1350, 28, '#000', -1, (3, '#fff'), name='card-see-all')
    T(s, 287, 1210, 'See the', 18, '#fff', 'c'); T(s, 287, 1236, 'whole drop', 18, '#fff', 'c')
    return s

def prod_top(s, info_h=330, sold=False):
    top(s)
    s.poly([(250, 60), (262, 60), (200, s.H), (188, s.H)], '#fff', 'stripe')
    s.poly([(262, 60), (W, 60), (W, s.H), (200, s.H)], '#f00', 'red')
    s.card(16, 72, 374, 420, 34, '#f00', 0, (4, '#fff'), name='product-photo-card')
    s.pill(30, 86, 84, 114, 'New', '#fff', '#000', w=26, border=(3, '#000'))
    s.add(f'<img class="a" alt="hoodie" src="{IMG["hoodie_user"]}" style="left:50px;top:96px;width:290px;height:308px">')
    y = 440
    s.card(16, y, 374, y + info_h, 34, '#fff', 0.8, name='info-card')
    o = 0
    if sold:
        error_banner(s, 30, y + 18, 360, y + 66, 'XL is sold out. Try M or L.'); o = 62
    T(s, 34, y + 38 + o, 'Phantom Thief Hoodie', 20, rot=0.8); T(s, 34, y + 76 + o, '18 900 ₸', 28, rot=0.8)
    s.pill(34, y + 100 + o, 170, y + 128 + o, 'In stock · 120 left', '#000', '#fff', w=104)
    T(s, 34, y + 150 + o, 'Size ·', 12, '#555'); T(s, 72, y + 150 + o, 'Size guide', 12, style='text-decoration:underline')
    chips(s, 34, y + 190 + o, None if sold else 'M', 'XL' if sold else None)
    by = y + 236 + o
    if sold:
        b(s, 34, by, 174, by + 48, 'Notify me', 'black', 15, sk=1); b(s, 192, by, 340, by + 48, 'Add to cart', 'dgrey', 15, sk=3, cls='t sys')
    else:
        b(s, 34, by, 194, by + 48, 'Add to cart', 'black', 15, sk=1); b(s, 212, by + 2, 340, by + 46, 'Try it on', 'grey', 14, sk=3)
    fy = y + info_h + 20
    s.card(16, fy, 374, fy + 116, 30, '#fff', -0.5, name='fit-reviews')
    T(s, 34, fy + 30, 'Fit reviews', 15); T(s, 34, fy + 60, '178 cm · size M · fits true · 08.12.2026', 11, '#444'); T(s, 34, fy + 86, '165 cm · size S · slightly long · 02.12.2026', 11, '#444')

def m19():
    s = M('M19_Offer_Product', 1000); prod_top(s); stars(s); return s

def m21():
    s = M('M21_Offer_SoldOut_Error', 1060); prod_top(s, 392, True); stars(s); return s

def dim(s): s.add(f'<div class="a" data-name="dim" style="left:0;top:0;width:{s.W}px;height:{s.H}px;background:rgba(0,0,0,0.7)"></div>')

def sheet(s, y, title=None):
    s.card(0, y, W, s.H + 40, 34, '#fff', 0, name='bottom-sheet')
    s.add(s.box(165, y + 14, 225, y + 20, 'background:#BBB;border-radius:6px', name='handle'))
    if title: T(s, 20, y + 52, title, 22)

def m20():
    s = M('M20_Offer_Cart_Success'); prod_top(s); stars(s); dim(s); sheet(s, 420, 'Cart (1)')
    s.card(16, 500, 374, 600, 24, '#fff', 0, (3, '#000'), name='cart-item')
    s.img('hoodie_sm', 26, 508, 100, 592, name='hoodie-thumb')
    T(s, 112, 528, 'Phantom Thief Hoodie', 15); T(s, 112, 552, 'Size M · 1 pc', 12, '#555'); T(s, 112, 578, 'Remove', 12, '#B00000', style='text-decoration:underline')
    T(s, 360, 552, '18 900 ₸', 16, anchor='r')
    T(s, 20, 636, 'Total', 18); T(s, 370, 636, '18 900 ₸', 20, anchor='r')
    b(s, 20, 670, 190, 718, 'Checkout', 'black', 16, sk=1); b(s, 206, 672, 366, 716, 'Keep shopping', 'grey', 14, sk=3)
    s.pill(20, 360, 170, 396, 'Added to cart', '#fff', '#000', w=92, border=(3, '#000'), slab=(6, 6))
    return s

def m22():
    s = M('M22_Checkout_OrderPlaced_Success'); top(s); stars(s)
    s.card(16, 170, 374, 560, 34, '#fff', -1, name='order-card')
    s.title(36, 200, 354, 290, 'Order placed', -5)
    T(s, 195, 330, 'Order № 24-0318 · 12.12.2026', 16, anchor='c', rot=-1)
    T(s, 195, 362, 'Phantom Thief Hoodie · size M', 12, '#444', 'c', -1); T(s, 195, 384, '18 900 ₸ · delivery to Almaty by 15.12.2026', 12, '#444', 'c', -1)
    b(s, 60, 420, 330, 466, 'Back to home', 'black', 16, sk=1); b(s, 60, 486, 330, 530, 'Try another look', 'grey', 15, sk=3)
    return s

def prof_head(s, active='Privacy'):
    bg_prof(s); top(s)
    s.add(s.box(16, 72, 374, 246, 'background:#fff;border-radius:30px',
                f'<div class="a" style="left:14px;top:14px;width:128px;height:146px;background:#000;border-radius:20px;overflow:hidden"><img class="a" alt="joker-portrait" src="{IMG["joker"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:62% 0"></div>', rot=-2, name='profile-card'))
    T(s, 172, 118, 'Amankhan B.', 20, rot=-2); T(s, 172, 146, 'Member since 11.12.2026', 11, '#555', rot=-2)
    b(s, 172, 176, 330, 214, 'New try-on', 'black', 14, (6, 6), sk=1)
    s.title(10, 266, 132, 300, 'Saved looks', -3); s.title(148, 268, 238, 298, 'Account', -2); s.title(256, 266, 340, 300, 'Privacy', -3)

def m23():
    s = M('M23_Profile_Privacy', 900); prof_head(s); stars(s)
    s.card(16, 322, 374, 790, 32, '#fff', -0.5, name='privacy-card')
    T(s, 34, 356, 'Privacy centre', 22)
    rows = [('Camera access', 'Only used when you press Use camera.', 'on'), ('Delete photos after every session', 'Try-on photos are removed when you finish.', 'always'), ('Save my body measurements', 'Keeps height and size for faster try-ons.', 'off')]
    for i, (t, d, k) in enumerate(rows):
        y = 400 + i * 102
        T(s, 34, y, t, 15); T(s, 34, y + 26, d, 11, '#555')
        if k == 'on': s.add(s.box(300, y + 46, 356, y + 76, 'background:#000;border-radius:999px', '<div class="a" style="left:30px;top:5px;width:20px;height:20px;border-radius:50%;background:#fff"></div>', name='toggle-on'))
        elif k == 'off': s.add(s.box(300, y + 46, 356, y + 76, 'background:#D9D9D9;border:3px solid #000;border-radius:999px', '<div class="a" style="left:2px;top:2px;width:20px;height:20px;border-radius:50%;background:#fff;border:2px solid #000"></div>', name='toggle-off'))
        else: s.pill(268, y + 46, 356, y + 76, 'Always on', '#000', '#fff', w=56)
        s.card(34, y + 88, 356, y + 90, 1, '#D0D0D0', 0, name='divider')
    b(s, 34, 712, 214, 756, 'Delete all my data', 'grey', 14, sk=3, color='#C00000')
    T(s, 232, 734, 'Last check · 12.12.2026', 11, '#555')
    return s

def m24(err=False):
    s = M('M25_Checkout_Payment_Error' if err else 'M24_Checkout', 1460 if err else 1380); top(s)
    s.poly([(0, 880), (W, 820), (W, 832), (0, 892)], '#fff', 'stripe'); s.poly([(0, 892), (W, 832), (W, s.H), (0, s.H)], '#f00', 'red')
    s.title(12, 70, 200, 130, 'Checkout', -3)
    s.card(16, 146, 374, 800, 32, '#fff', -0.6, name='checkout-form')
    T(s, 34, 178, 'Delivery', 20)
    for i, (l, v) in enumerate([('Full name', 'Baimyshev Amankhan'), ('Phone', '+7 701 234 56 78'), ('City', 'Almaty'), ('Address', 'Abay Ave 10, apt 25')]):
        field(s, 34, 202 + i * 66, 322, l, v)
    def opt(y, t, sub, sel):
        s.card(34, y, 356, y + 54, 16, '#000' if sel else '#fff', 0, (3, '#000'), name=f'option-{t}')
        s.add(s.box(48, y + 17, 68, y + 37, f'border-radius:50%;background:{"#f00" if sel else "#fff"};border:3px solid {"#fff" if sel else "#000"}', name='radio'))
        T(s, 82, y + 20, t, 14, '#fff' if sel else '#000'); T(s, 82, y + 40, sub, 11, '#bbb' if sel else '#555')
    opt(474, 'Courier · 1 500 ₸', 'Arrives in 2–3 days', True); opt(536, 'Pickup point · Free', 'Ready in 3–5 days', False)
    T(s, 34, 618, 'Payment', 20)
    opt(640, 'Card', 'Ends in 1234', True); opt(702, 'Kaspi QR', 'Scan to pay', False)
    if err: T(s, 34, 772, '! Card declined. Pick Kaspi QR or another card.', 12, '#B00000')
    else: s.pill(34, 762, 196, 790, 'Preview error (demo)', '#D9D9D9', '#000', w=124)
    y0 = 830
    s.card(16, y0, 374, y0 + (430 if err else 340), 32, '#fff', 1, name='order-summary')
    o = 0
    if err: error_banner(s, 30, y0 + 18, 360, y0 + 66, 'Payment declined. Not charged.'); o = 70
    T(s, 34, y0 + 36 + o, 'Your order', 20)
    s.card(34, y0 + 58 + o, 100, y0 + 124 + o, 12, '#EDEDED', 0, name='thumb'); s.img('hoodie_sm', 38, y0 + 62 + o, 96, y0 + 120 + o, name='hoodie-thumb')
    T(s, 114, y0 + 80 + o, 'Phantom Thief Hoodie', 14); T(s, 114, y0 + 102 + o, 'Size M · 1 pc', 11, '#555'); T(s, 356, y0 + 102 + o, '18 900 ₸', 14, anchor='r')
    for i, (a, c) in enumerate([('Items', '18 900 ₸'), ('Delivery', '1 500 ₸')]):
        T(s, 34, y0 + 150 + o + i * 26, a, 13, '#555'); T(s, 356, y0 + 150 + o + i * 26, c, 13, '#555', 'r')
    T(s, 34, y0 + 216 + o, 'Total', 18); T(s, 356, y0 + 216 + o, '20 400 ₸', 24, anchor='r')
    b(s, 34, y0 + 248 + o, 264, y0 + 296 + o, 'Try payment again' if err else 'Place order', 'black', 16, sk=1)
    T(s, 34, y0 + 318 + o, 'By placing the order you agree to the terms.', 10, '#777')
    stars(s)
    return s

def m26():
    s = M('M26_Camera_Live'); top(s)
    s.poly([(0, 640), (W, 600), (W, 612), (0, 652)], '#fff', 'stripe'); s.poly([(0, 652), (W, 612), (W, s.H), (0, s.H)], '#f00', 'red')
    s.add(s.box(16, 66, 374, 586, 'background:#111;border-radius:30px;overflow:hidden;border:3px solid #fff',
                f'<img class="a" alt="camera-feed" src="{IMG["photo"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:0.85">', rot=-0.8, name='camera-view'))
    s.add(s.box(110, 100, 280, 540, 'border:3px dashed #fff;border-radius:90px 90px 20px 20px', rot=-0.8, name='body-guide'))
    s.pill(30, 82, 140, 110, '● Camera on', '#000', '#fff', w=70, border=(2, '#fff'))
    s.add(s.box(306, 80, 356, 130, 'background:#f00;border-radius:50%;border:3px solid #fff;color:#000;font-family:p5hatty;font-size:30px;line-height:1', '3', cls='a c', name='countdown'))
    s.pill(40, 540, 350, 572, 'Step back until your whole body fits', '#fff', '#000', w=230)
    s.title(16, 666, 230, 716, 'Strike a pose', -4)
    b(s, 16, 740, 200, 790, 'Take photo', 'white', 17, sk=1); b(s, 220, 744, 330, 788, 'Upload', 'grey', 15, sk=3)
    T(s, 16, 820, 'The camera turns off when you leave.', 12, '#000')
    return s

def m27():
    s = M('M27_Cart_Empty'); prod_top(s); stars(s); dim(s); sheet(s, 420, 'Cart (0)')
    s.card(16, 490, 374, 700, 30, '#fff', 0, (4, '#000', 'dashed'), name='empty-state')
    s.add(f'<img class="a" alt="falling-thief" src="{IMG["pose13"]}" style="left:140px;top:506px;width:110px;height:90px;object-fit:contain">')
    T(s, 195, 624, 'Your cart is empty', 18, anchor='c'); T(s, 195, 652, 'Nothing stolen yet. Find something that fits.', 12, '#555', 'c')
    b(s, 20, 730, 220, 778, 'Browse the drop', 'black', 16, sk=1)
    return s

def m28():
    s = M('M28_Size_Guide'); prod_top(s); stars(s); dim(s); sheet(s, 300)
    s.title(16, 330, 200, 384, 'Size guide', -3)
    s.add(s.box(330, 334, 362, 366, 'background:#000;border-radius:50%;color:#fff;font-family:p5hatty;font-size:16px;line-height:1', '✕', cls='a c', name='close'))
    T(s, 20, 404, 'Measurements in cm, laid flat', 12, '#555')
    cols = [24, 110, 196, 282]
    for x, h in zip(cols, ['Size', 'Chest', 'Length', 'Shoulders']): T(s, x, 432, h, 12, '#555')
    for i, r in enumerate([('S', '100', '68', '44'), ('M', '106', '71', '46'), ('L', '112', '74', '48'), ('XL', '118', '77', '50')]):
        y = 448 + i * 50; sel = r[0] == 'M'
        s.card(16, y, 374, y + 42, 14, '#f00' if sel else ('#F2F2F2' if i % 2 == 0 else '#fff'), 0, (3, '#000') if sel else None, name=f'row-{r[0]}')
        for x, v in zip(cols, r): T(s, x, y + 21, v, 16)
    s.pill(20, 662, 240, 692, 'Your fit: M · from your try-on', '#000', '#fff', w=170)
    T(s, 20, 718, 'It runs oversized. Between sizes? Go smaller.', 12)
    b(s, 20, 744, 150, 790, 'Got it', 'black', 16, sk=1)
    return s

def m29():
    s = m23(); s.name = 'M29_Delete_Data_Confirm'; dim(s); sheet(s, 400)
    s.title(16, 430, 300, 486, 'Delete everything?', -3)
    T(s, 20, 516, 'This removes your saved looks, measurements', 13); T(s, 20, 538, 'and account details. It can’t be undone.', 13)
    s.card(16, 560, 374, 606, 16, '#000', 0, (3, '#f00'), name='warning'); T(s, 30, 583, '3 saved looks · 175 cm · M · email', 12, '#fff')
    T(s, 20, 630, 'Type DELETE to confirm', 11, '#555')
    s.card(20, 642, 370, 684, 14, '#F0F0F0', 0, (3, '#000'), name='input-confirm'); T(s, 34, 663, 'DELETE', 16, cls='t sys')
    b(s, 20, 712, 200, 760, 'Delete my data', 'red', 15, slabc='#000', sk=1); b(s, 218, 714, 318, 758, 'Cancel', 'grey', 15, sk=3)
    return s

def m30():
    s = M('M30_Error_404'); top(s)
    s.poly([(0, 520), (W, 460), (W, 472), (0, 532)], '#fff', 'stripe'); s.poly([(0, 532), (W, 472), (W, s.H), (0, s.H)], '#f00', 'red')
    s.star(18, 794, 230)
    s.add(f'<img class="a" alt="pose-02" src="{IMG["pose02"]}" style="left:150px;top:500px;width:260px;height:344px;object-fit:contain">')
    s.title(12, 110, 200, 170, 'Page', -5); s.title(40, 160, 330, 226, 'not found', -4)
    T(s, 16, 268, 'This page was stolen.', 20, '#fff'); T(s, 16, 296, 'Probably by us.', 20, '#fff'); T(s, 16, 328, 'Error 404 · the link is old or broken.', 12, '#999')
    b(s, 16, 370, 186, 418, 'Back to home', 'white', 16, sk=1); b(s, 200, 374, 340, 416, 'See the drop', 'grey', 14, sk=3)
    return s

def m31():
    s = M('M31_Menu'); s.add(f'<div class="a" data-name="dim" style="left:0;top:0;width:{W}px;height:{s.H}px;background:rgba(0,0,0,0.65)"></div>')
    s.poly([(0, 0), (348, 0), (300, 844), (0, 844)], '#f00', 'red-slab'); s.poly([(0, 0), (334, 0), (288, 844), (0, 844)], '#fff', 'stripe'); s.poly([(0, 0), (324, 0), (278, 844), (0, 844)], '#000', 'menu-panel')
    s.add(f'<img class="a" alt="close" src="{gen.uri(gen.A + "ui/icon-burger-open.png", 160)}" style="left:16px;top:14px;width:52px;height:32px;object-fit:contain">')
    for i, (t, w, r) in enumerate([('Home', 150, -3), ('Shop the drop', 240, 2), ('Try it on', 170, -2), ('My looks', 160, 3), ('Account', 150, -2), ('Privacy', 140, 2)]):
        y = 110 + i * 72; s.title(28, y, 28 + w, y + 54, t, r)
    s.pill(28, 580, 120, 612, 'Sing In', '#C94A4A', '#000', w=48)
    T(s, 28, 660, 'Fan concept. Not affiliated', 11, '#888'); T(s, 28, 678, 'with Atlus or SEGA.', 11, '#888')
    return s

PHONES = [m14, lambda: m15(False), lambda: m15(True), m17, m18, m19, m20, m21, m22, m23, lambda: m24(False), lambda: m24(True), m26, m27, m28, m29, m30, m31]
