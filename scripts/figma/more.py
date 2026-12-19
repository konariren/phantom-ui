import gen, auth
from gen import S, IMG, K, page
from auth import d_base, d_card, d_head, d_field, m_base, m_card, m_head
from mob import T, b, field
IMG['p10'] = gen.uri(gen.A + 'poses/pose-10.png', 900)

def D10():
    s = d_base('A10_Set_New_Password', 'New password', 940, 'p10', (1180, 200, 2420, 1440))
    d_card(s, 1240)
    d_head(s, 560, 'Set a new password', 'You’re signed in. Pick one you’ll remember.')
    d_field(s, 198, 700, 940, 'New password', '••••••••••')
    d_field(s, 198, 860, 940, 'Repeat password', '••••••••••')
    s.txt(200, 1015, 'At least 8 characters and one number.', size=24, color='#555')
    s.btn(208, 1075, 580, 1158, 'Save password', 'black', (17, 17), w=195, sk=1)
    s.btn(615, 1078, 860, 1153, 'Not now', 'grey', (17, 17), w=110, sk=3)
    return s

def M10():
    s = m_base('MA10_Set_New_Password', 'New password', 240, 'p10', (230, 50, 390, 200))
    m_card(s, 180, 540)
    m_head(s, 214, 'Set a new password', 'You’re signed in. Pick one you’ll remember.')
    field(s, 32, 270, 326, 'New password', '••••••••••')
    field(s, 32, 336, 326, 'Repeat password', '••••••••••')
    T(s, 32, 410, 'At least 8 characters and one number.', 11, '#555')
    b(s, 32, 440, 192, 486, 'Save password', 'black', 15, sk=1); b(s, 210, 442, 320, 484, 'Not now', 'grey', 13, sk=3)
    return s

def frag(name, W, H, head, sub, hs, ss, bw, bh, bfs):
    s = S(name, W, H, 1)
    s.card(0, 0, W - 10, H - 10, 26, '#000', 0, (4, '#f00'), name='signup-offer')
    s.txt(28, 40, head, size=hs, color='#fff'); s.txt(28, 40 + hs + 6, sub, size=ss, color='#bbb')
    y = 40 + hs + ss + 30
    s.btn(28, y, 28 + bw, y + bh, 'Create account', 'white', (7, 7), w=gen._adv(gen.HATTY, 'Create account') * bfs, sk=1)
    return s

def FD(): return frag('frag-b5-desktop', 640, 172, 'Save this order to an account', 'Track delivery and keep your looks in one place.', 24, 15, 220, 46, 17)
def FP(): return frag('frag-b5-phone', 358, 150, 'Save this order to an account', 'Track delivery and keep your looks.', 17, 12, 170, 40, 14)
def FS():  # menu pills
    out = []
    for nm, w, h, fs in [('frag-signin-desktop', 140, 44, 24), ('frag-signin-phone', 92, 32, 16)]:
        s = S(nm, w, h, 1); s.pill(0, 0, w, h, 'Sign In', '#C94A4A', '#000', w=gen._adv(gen.HATTY, 'Sign In') * fs); out.append(s)
    return out

if __name__ == '__main__':
    import os
    os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
    from playwright.sync_api import sync_playwright
    ss = [D10(), M10(), FD(), FP()]
    for x in ss[2:]: x.html_ = x.html
    html = page(ss).replace('</style>', '.pg[data-name^="frag"]{background:transparent}</style>')
    open('auth/more.html', 'w').write(html)
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for s in ss:
            open(f'auth/{s.name}.html', 'w').write(page([s]).replace('</style>', '.pg[data-name^="frag"]{background:transparent}</style>'))
            pg = br.new_page(viewport={'width': s.W, 'height': s.H}); pg.goto('file://' + os.path.abspath(f'auth/{s.name}.html')); pg.wait_for_timeout(300)
            pg.locator('.pg').screenshot(path=f'auth/{s.name}.png'); pg.close()
        br.close()
    print('ok')
