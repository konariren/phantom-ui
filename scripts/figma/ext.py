"""D9 My orders, D10 Order details, E3 Loading, E4 No connection (desktop + phone) and D2 add-on buttons."""
import gen
from gen import S, IMG, K, page
import mob
from mob import M, top, T, b, bg_prof, stars as mstars, W
IMG['p1'] = gen.uri(gen.A + 'poses/pose-01.png', 900)
IMG['p7'] = gen.uri(gen.A + 'poses/pose-07.png', 700)

def prof_left(s):
    s.poly([(822, 128), (2420, 128), (2420, 1512), (680, 1512)], '#f00', 'red'); s.stars()
    s.add(s.box(130, 180, 678, 640, f'background:#fff;border-radius:{s.k(70)}px',
                f'<div class="a" data-name="portrait" style="left:{s.k(35)}px;top:{s.k(35)}px;width:{s.k(473)}px;height:{s.k(248)}px;background:#000;border-radius:{s.k(40)}px;overflow:hidden"><img class="a" alt="joker-portrait" src="{IMG["joker"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:50% 0"></div>', rot=-2, name='profile-card'))
    s.txt(173, 515, 'Amankhan B.', w=257, style='transform:rotate(-2deg)'); s.txt(173, 577, 'Member since 11.12.2026', w=279, color='#555', style='transform:rotate(-2deg)')
    s.btn(135, 670, 450, 757, 'New try-on', 'white', (17, 17), w=155, sk=1)

def thumb(s, key, x0, y0, x1, y1, name='thumb'):
    s.card(x0, y0, x1, y1, 22, '#F0F0F0', 0, (4, '#000'), name=name)
    s.img(key, x0 + 8, y0 + 8, x1 - 8, y1 - 8, style='object-fit:contain', name='product')

def D9():
    s = S('D9_My_Orders', 1440, 900, K); s.topbar(); prof_left(s)
    s.title(805, 183, 1215, 287, 'My orders', -3)
    s.card(805, 320, 2290, 1180, 75, '#fff', -0.5, name='orders-card')
    s.txt(863, 413, 'Your orders', size=42); s.txt(1300, 413, '2 orders', size=26, color='#555')
    rows = [(500, 'hoodie_sm', 'Order № 24-0318 · 12.12.2026', 'Phantom Thief Hoodie · size M', '20 400 ₸', 'On the way', '#f00', '#000', True),
            (780, 'tee', 'Order № 24-0207 · 02.02.2026', 'Skull tee · size L', '11 000 ₸', 'Delivered', '#D9D9D9', '#000', False)]
    for y, key, t, d, price, st, fill, col, track in rows:
        thumb(s, key, 865, y, 1065, y + 200)
        s.txt(1110, y + 45, t, size=32); s.txt(1110, y + 100, d, size=26, color='#555'); s.txt(1110, y + 155, price, size=32)
        s.pill(1800, y + 20, 2050 if st == 'On the way' else 2000, y + 82, st, fill, col, w=150 if st == 'On the way' else 120)
        if track: s.btn(1800, y + 115, 2100, y + 192, 'Track order', 'black', (14, 14), w=165, sk=1)
        else: s.btn(1800, y + 118, 2080, y + 188, 'Buy again', 'grey', (14, 14), w=125, sk=3)
    s.card(866, 735, 2224, 739, 2, '#D0D0D0', -0.3, name='divider')
    s.txt(865, 1060 + 40, 'Guest orders show up here after you sign up with the same phone.', size=24, color='#555')
    return s

def D10():
    s = S('D10_Order_Details', 1440, 900, K); s.topbar(); prof_left(s)
    s.title(805, 183, 1330, 287, 'Order 24-0318', -3)
    s.card(805, 320, 2290, 1260, 75, '#fff', -0.5, name='order-card')
    s.txt(863, 410, 'On the way', size=42); s.txt(863, 465, 'Arrives by 15.12.2026 · courier', size=26, color='#555')
    steps = [('Placed', '12.12'), ('Packed', '13.12'), ('On the way', '14.12'), ('Delivered', 'by 15.12')]
    x0, x1, y = 900, 2180, 580
    s.card(x0, y - 6, x1, y + 6, 6, '#D0D0D0', 0, name='track-line')
    s.card(x0, y - 6, x0 + (x1 - x0) * 2 / 3, y + 6, 6, '#f00', 0, name='track-progress')
    for i, (lab, dt) in enumerate(steps):
        cx = x0 + (x1 - x0) * i / 3; done = i <= 2; cur = i == 2
        r = 30 if cur else 22
        s.card(cx - r, y - r, cx + r, y + r, r, '#f00' if done else '#fff', 0, (6, '#000'), name=f'step-{lab}')
        s.txt(cx, y + 75, lab, size=28 if cur else 24, anchor='c', color='#000' if done else '#888')
        s.txt(cx, y + 115, dt, size=22, anchor='c', color='#555')
    s.card(866, 760, 2224, 764, 2, '#D0D0D0', -0.3, name='divider')
    thumb(s, 'hoodie_sm', 865, 800, 1025, 960)
    s.txt(1065, 845, 'Phantom Thief Hoodie', size=32); s.txt(1065, 895, 'Size M · 1 item', size=24, color='#555'); s.txt(2224, 845, '18 900 ₸', size=32, anchor='r')
    s.txt(1065, 940, 'Courier to Abay Ave 10, apt 25, Almaty', size=24, color='#555'); s.txt(2224, 940, '1 500 ₸', size=24, anchor='r', color='#555')
    s.txt(1065, 1010, 'Total', size=32); s.txt(2224, 1010, '20 400 ₸', size=36, anchor='r')
    s.btn(873, 1110, 1225, 1190, 'Back to orders', 'grey', (14, 14), w=190, sk=3)
    s.txt(1270, 1150, 'Need help? Write to us', size=24, style='text-decoration:underline')
    return s

def E3():
    s = S('E3_Loading', 1440, 900, 1); s.add('<div class="a" style="left:0;top:0;width:1440px;height:900px;background:#000"></div>')
    s.poly([(0, 640), (1440, 520), (1440, 536), (0, 656)], '#fff', 'stripe'); s.poly([(0, 656), (1440, 536), (1440, 900), (0, 900)], '#f00', 'red')
    s.star(85, 865, 430); s.star(1360, 860, 410)
    s.img('logo', 560, 180, 880, 300, style='object-fit:contain', name='logo-big')
    s.title(470, 330, 970, 440, 'Loading the drop', -3)
    s.card(470, 480, 970, 512, 16, '#222', 0, (3, '#fff'), name='progress')
    s.card(474, 484, 774, 508, 12, '#f00', 0, name='progress-fill')
    s.txt(720, 552, 'Tip: stand straight in your photo for a better fit.', size=18, color='#bbb', anchor='c')
    return s

def E4():
    s = S('E4_No_Connection', 1440, 900, 1); s.topbar() if False else None
    s.add('<div class="a" style="left:0;top:0;width:1440px;height:900px;background:#000"></div>')
    mob_top_desktop(s)
    s.poly([(0, 600), (1440, 430), (1440, 446), (0, 616)], '#fff', 'stripe'); s.poly([(0, 616), (1440, 446), (1440, 900), (0, 900)], '#f00', 'red')
    s.star(85, 865, 430)
    s.img('p1', 700, 420, 1440, 900, style='object-fit:contain;object-position:100% 100%', name='character')
    s.title(80, 130, 700, 290, 'No connection', -4)
    s.txt(90, 340, 'We lost the signal. Your cart is safe.', size=30, color='#fff')
    s.txt(90, 385, 'Check your internet and try again.', size=18, color='#bbb')
    s.btn(90, 460, 330, 525, 'Try again', 'white', (14, 14), w=110, sk=1)
    s.btn(355, 465, 595, 520, 'Saved looks', 'grey', (12, 12), w=118, sk=3)
    return s

def mob_top_desktop(s):
    import new
    new.top(s)

# ---------- phone ----------
def prof_head(s, _=None):
    bg_prof(s); top(s)
    s.add(s.box(16, 72, 374, 246, 'background:#fff;border-radius:30px',
                f'<div class="a" style="left:14px;top:14px;width:128px;height:146px;background:#000;border-radius:20px;overflow:hidden"><img class="a" alt="joker-portrait" src="{IMG["joker"]}" style="left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:62% 0"></div>', rot=-2, name='profile-card'))
    T(s, 172, 118, 'Amankhan B.', 20, rot=-2); T(s, 172, 146, 'Member since 11.12.2026', 11, '#555', rot=-2)
    b(s, 172, 176, 330, 214, 'New try-on', 'black', 14, (6, 6), sk=1)

def mD9():
    s = M('MD9_My_Orders', 900); prof_head(s, None); mstars(s)
    s.title(10, 266, 160, 300, 'My orders', -3)
    s.card(16, 322, 374, 800, 32, '#fff', -0.5, name='orders-card')
    T(s, 34, 356, 'Your orders', 22); T(s, 356, 356, '2 orders', 12, '#555', anchor='r')
    rows = [(390, 'hoodie_sm', 'Order № 24-0318', 'Hoodie · M · 20 400 ₸', 'On the way', '#f00', True),
            (590, 'tee', 'Order № 24-0207', 'Skull tee · L · 11 000 ₸', 'Delivered', '#D9D9D9', False)]
    for y, key, t, d, st, fill, track in rows:
        s.card(34, y, 124, y + 90, 14, '#F0F0F0', 0, (3, '#000'), name='thumb'); s.img(key, 40, y + 6, 118, y + 84, style='object-fit:contain', name='product')
        T(s, 138, y + 14, t, 14); T(s, 138, y + 38, d, 12, '#555')
        s.pill(138, y + 56, 138 + (96 if track else 80), y + 82, st, fill, '#000', w=58 if track else 48)
        if track: b(s, 34, y + 110, 194, y + 152, 'Track order', 'black', 14, sk=1)
        else: b(s, 34, y + 110, 164, y + 150, 'Buy again', 'grey', 13, sk=3)
    s.card(34, 572, 356, 574, 1, '#D0D0D0', 0, name='divider')
    T(s, 34, 770, 'Guest orders appear after you sign up.', 11, '#555')
    return s

def mD10():
    s = M('MD10_Order_Details', 960); prof_head(s, None); mstars(s, 870)
    s.title(10, 266, 220, 300, 'Order 24-0318', -3)
    s.card(16, 322, 374, 870, 32, '#fff', -0.5, name='order-card')
    T(s, 34, 356, 'On the way', 22); T(s, 34, 382, 'Arrives by 15.12.2026 · courier', 12, '#555')
    steps = [('Placed', '12.12'), ('Packed', '13.12'), ('On the way', '14.12'), ('Delivered', 'by 15.12')]
    x = 60; y0 = 420
    s.card(x - 3, y0, x + 3, y0 + 210, 3, '#D0D0D0', 0, name='track-line'); s.card(x - 3, y0, x + 3, y0 + 140, 3, '#f00', 0, name='track-progress')
    for i, (lab, dt) in enumerate(steps):
        cy = y0 + i * 70; done = i <= 2; cur = i == 2; r = 13 if cur else 10
        s.card(x - r, cy - r, x + r, cy + r, r, '#f00' if done else '#fff', 0, (3, '#000'), name=f'step-{lab}')
        T(s, 92, cy - 6, lab, 15 if cur else 14, '#000' if done else '#888'); T(s, 92, cy + 14, dt, 11, '#555')
    s.card(34, 660, 356, 662, 1, '#D0D0D0', 0, name='divider')
    s.card(34, 676, 104, 746, 12, '#F0F0F0', 0, (3, '#000'), name='thumb'); s.img('hoodie_sm', 40, 682, 98, 740, style='object-fit:contain', name='product')
    T(s, 118, 690, 'Phantom Thief Hoodie', 14); T(s, 118, 712, 'Size M · 18 900 ₸', 12, '#555'); T(s, 118, 732, 'Courier · 1 500 ₸', 12, '#555')
    T(s, 34, 772, 'Total', 16); T(s, 356, 772, '20 400 ₸', 18, anchor='r')
    b(s, 34, 800, 194, 842, 'Back to orders', 'grey', 13, sk=3); T(s, 210, 822, 'Need help?', 12, style='text-decoration:underline')
    return s

def mE3():
    s = M('ME3_Loading'); s.add(f'<div class="a" style="left:0;top:0;width:{W}px;height:844px;background:#000"></div>')
    s.poly([(0, 560), (W, 500), (W, 512), (0, 572)], '#fff', 'stripe'); s.poly([(0, 572), (W, 512), (W, 844), (0, 844)], '#f00', 'red')
    s.star(18, 794, 230); s.star(330, 790, 230)
    s.img('logo', 115, 210, 275, 270, style='object-fit:contain', name='logo-big')
    s.title(40, 300, 350, 370, 'Loading the drop', -3)
    s.card(60, 400, 330, 420, 10, '#222', 0, (2, '#fff'), name='progress'); s.card(63, 403, 225, 417, 7, '#f00', 0, name='progress-fill')
    T(s, 195, 450, 'Tip: stand straight for a better fit.', 12, '#bbb', anchor='c')
    return s

def mE4():
    s = M('ME4_No_Connection'); s.add(f'<div class="a" style="left:0;top:0;width:{W}px;height:844px;background:#000"></div>'); top(s)
    s.poly([(0, 520), (W, 460), (W, 472), (0, 532)], '#fff', 'stripe'); s.poly([(0, 532), (W, 472), (W, s.H), (0, s.H)], '#f00', 'red')
    s.star(18, 794, 230)
    s.img('p1', 80, 560, 390, 844, style='object-fit:contain;object-position:100% 100%', name='character')
    s.title(12, 110, 160, 170, 'No', -5); s.title(30, 160, 330, 226, 'connection', -4)
    T(s, 16, 268, 'We lost the signal.', 20, '#fff'); T(s, 16, 296, 'Your cart is safe.', 20, '#fff'); T(s, 16, 328, 'Check your internet and try again.', 12, '#bbb')
    b(s, 16, 370, 166, 418, 'Try again', 'white', 16, sk=1); b(s, 182, 374, 322, 416, 'Saved looks', 'grey', 14, sk=3)
    return s

# ---------- D2 add-ons ----------
def FD2():
    s = S('frag-d2-desktop', 270, 140, 1)
    s.btn(0, 0, 250, 54, 'My orders', 'black', (9, 9), w=gen._adv(gen.HATTY, 'My orders') * 19, sk=1)
    s.btn(0, 76, 170, 124, 'Log out', 'grey', (9, 9), w=gen._adv(gen.HATTY, 'Log out') * 17, sk=3)
    return s

def FP2():
    s = S('frag-d2-phone', 200, 52, 1)
    s.btn(0, 0, 112, 43, 'My orders', 'grey', (6, 6), w=gen._adv(gen.HATTY, 'My orders') * 13, sk=3)
    s.txt(132, 22, 'Log out', size=13, style='text-decoration:underline')
    return s

DESK = [D9, D10, E3, E4]
PHONE = [mD9, mD10, mE3, mE4]
FRAGS = [FD2, FP2]

if __name__ == '__main__':
    import os
    os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
    from playwright.sync_api import sync_playwright
    ss = [f() for f in DESK + PHONE + FRAGS]
    css = '.pg[data-name^="frag"]{background:transparent}</style>'
    open('auth/ext.html', 'w').write(page(ss).replace('</style>', css))
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for s in ss:
            open(f'auth/{s.name}.html', 'w').write(page([s]).replace('</style>', css))
            pg = br.new_page(viewport={'width': s.W, 'height': s.H}); pg.goto('file://' + os.path.abspath(f'auth/{s.name}.html')); pg.wait_for_timeout(300)
            pg.locator('.pg').screenshot(path=f'auth/{s.name}.png'); pg.close()
        br.close()
    print('ok')
