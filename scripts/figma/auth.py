"""A5-A9 account screens (sign up, log in, verify code, sign-in error, forgot password), desktop + phone."""
import gen
from gen import S, IMG, K, onb_bg, page
import mob
from mob import M, top, bg_main, T, b, field, error_banner

for i in (2, 6, 7, 12):
    IMG[f'p{i}'] = gen.uri(gen.A + f'poses/pose-{i:02d}.png', 800)

CHECK = '<svg class="a" style="left:0;top:0" width="{w}" height="{w}" viewBox="0 0 26 26"><path d="M6 13 L11 19 L21 7" stroke="#000" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------------- desktop (display units, 2420 x 1512) ----------------
def d_base(name, title, tw, pose, pbox):
    s = S(name, 1440, 900, K); s.topbar(); onb_bg(s)
    s.img(pose, pbox[0], pbox[1], pbox[2], 1530, style='object-position:50% 100%', name='character')
    s.stars()
    s.pill(135, 180, 335, 262, 'Account', '#fff', '#000', w=118)
    s.title(138, 300, 138 + tw, 440, title, -3)
    return s

def d_field(s, x, y, w, label, value, err=False):
    s.txt(x, y, label, size=22, color='#555')
    s.card(x + 3, y + 19, x + w, y + 119, 22, '#F0F0F0', -0.3, (6, '#A00000' if err else '#000'), name=f'input-{label}')
    s.txt(x + 32, y + 71, value, size=38, cls='t sys')

def d_card(s, y1):
    s.card(130, 480, 1215, y1, 75, '#fff', -1.1, name='form-card')

def d_head(s, y, head, sub):
    s.txt(198, y, head, size=44); s.txt(198, y + 64, sub, size=26, color='#444')

def D5():
    s = d_base('A5_Sign_Up', 'Join the crew', 900, 'p6', (1230, 110, 2420, 1440))
    d_card(s, 1420)
    d_head(s, 560, 'Create your account', 'Save your looks and check out faster.')
    d_field(s, 198, 700, 940, 'Name', 'Amankhan')
    d_field(s, 198, 860, 940, 'Email or phone', '+7 701 234 56 78')
    d_field(s, 198, 1020, 940, 'Password', '••••••••')
    s.add(s.box(203, 1160, 247, 1204, 'background:#f00;border-radius:6px', CHECK.format(w=26), name='checkbox'))
    s.txt(272, 1182, 'I agree to the terms and the privacy policy', size=26)
    s.btn(208, 1240, 640, 1323, 'Create account', 'black', (17, 17), w=215, sk=1)
    s.btn(675, 1243, 985, 1318, 'Skip for now', 'grey', (17, 17), w=170, sk=3)
    s.txt(198, 1372, 'Already have an account?', size=26, color='#444')
    s.txt(515, 1372, 'Log in', size=26, style='text-decoration:underline')
    return s

def login_card(s, err=False):
    o = 140 if err else 0
    d_card(s, 1085 + o + (50 if err else 0) + 205)
    if err:
        s.card(195, 542, 1135, 662, 40, '#000', -0.5, (6, '#f00'), name='error-banner')
        s.pill(233, 588, 328, 628, 'Error', '#f00', '#000', w=62); s.txt(346, 601, 'Wrong email, phone or password.', size=30, color='#fff')
    d_head(s, 560 + o, 'Log in', 'Use the email or phone you signed up with.')
    d_field(s, 198, 700 + o, 940, 'Email or phone', '+7 701 234 56 78')
    d_field(s, 198, 860 + o, 940, 'Password', '••••••' if err else '••••••••', err)
    yo = 0
    if err: s.txt(200, 1022 + o, '! Check your password or reset it', size=26, color='#B00000'); yo = 50
    if not err: s.txt(1140, 1030 + o, 'Forgot password?', size=26, anchor='r', style='text-decoration:underline')
    by = 1085 + o + yo
    if err:
        s.btn(208, by, 520, by + 83, 'Try again', 'black', (17, 17), w=135, sk=1)
        s.btn(555, by + 3, 935, by + 78, 'Forgot password?', 'grey', (17, 17), w=220, sk=3)
    else:
        s.btn(208, by, 470, by + 83, 'Log in', 'black', (17, 17), w=92, sk=1)
        s.btn(505, by + 3, 815, by + 78, 'Skip for now', 'grey', (17, 17), w=170, sk=3)
        s.pill(850, by + 13, 1120, by + 70, 'Preview error (demo)', '#D9D9D9', '#000', w=213)
    s.txt(198, by + 150, 'New here?', size=26, color='#444')
    s.txt(335, by + 150, 'Create an account', size=26, style='text-decoration:underline')

def D6():
    s = d_base('A6_Log_In', 'Welcome back', 900, 'p12', (1230, 110, 2420, 1400)); login_card(s); return s

def D8():
    s = d_base('A8_Sign_In_Error', 'Welcome back', 900, 'p12', (1230, 110, 2420, 1400)); login_card(s, True); return s

def D7():
    s = d_base('A7_Verify_Code', 'Check your phone', 1130, 'p7', (1260, 130, 2420, 1440))
    d_card(s, 1210)
    d_head(s, 560, 'Enter the code', 'We sent 6 digits to +7 701 234 56 78.')
    for i, ch in enumerate(['4', '8', '2', '', '', '']):
        x = 203 + i * 158; act = i == 3
        s.card(x, 700, x + 130, 850, 22, '#F0F0F0' if not act else '#fff', -0.3, (8 if act else 6, '#f00' if act else '#000'), name=f'digit-{i+1}')
        if ch: s.txt(x + 65, 775, ch, size=64, anchor='c', cls='t sys')
    s.txt(200, 920, 'Didn’t get it? Resend code in 0:42', size=26, color='#555')
    s.btn(208, 985, 500, 1068, 'Confirm', 'black', (17, 17), w=120, sk=1)
    s.btn(535, 988, 900, 1063, 'Change number', 'grey', (17, 17), w=200, sk=3)
    s.txt(198, 1135, 'The code works for 10 minutes.', size=24, color='#777')
    return s

def D9():
    s = d_base('A9_Forgot_Password', 'Forgot password', 1100, 'p2', (1330, 120, 2380, 1440))
    d_card(s, 1110)
    d_head(s, 560, 'Reset your password', 'We’ll send a reset code to your email or phone.')
    d_field(s, 198, 700, 940, 'Email or phone', '+7 701 234 56 78')
    s.btn(208, 880, 520, 963, 'Send code', 'black', (17, 17), w=140, sk=1)
    s.btn(555, 883, 900, 958, 'Back to log in', 'grey', (17, 17), w=185, sk=3)
    s.txt(198, 1035, 'The code logs you in. Change your password in Account.', size=24, color='#777')
    return s

# ---------------- phone (390 x 844) ----------------
def m_base(name, title, tw, pose, pbox, H=844):
    s = M(name, H); bg_main(s, 640, 540)
    s.img(pose, *pbox, name='character')
    top(s); mob.stars(s)
    s.pill(16, 62, 104, 92, 'Account', '#fff', '#000', w=58)
    s.title(14, 104, 14 + tw, 160, title, -3)
    return s

def m_card(s, y0, y1): s.card(16, y0, 374, y1, 32, '#fff', -1, name='form-card')
def m_head(s, y, head, sub): T(s, 32, y, head, 20); T(s, 32, y + 26, sub, 12, '#444')
def link(s, x, y, pre, lk):
    T(s, x, y, pre, 12, '#444'); T(s, x + gen._adv(gen.HATTY, pre + ' ') * 12, y, lk, 12, style='text-decoration:underline')

def M5():
    s = m_base('MA5_Sign_Up', 'Join the crew', 230, 'p6', (250, 40, 390, 210), 860)
    m_card(s, 180, 640)
    m_head(s, 214, 'Create your account', 'Save your looks and check out faster.')
    field(s, 32, 270, 326, 'Name', 'Amankhan')
    field(s, 32, 336, 326, 'Email or phone', '+7 701 234 56 78')
    field(s, 32, 402, 326, 'Password', '••••••••')
    s.add(s.box(32, 474, 54, 496, 'background:#f00;border-radius:5px', CHECK.format(w=22), name='checkbox'))
    T(s, 64, 485, 'I agree to the terms and privacy policy', 12)
    b(s, 32, 520, 202, 566, 'Create account', 'black', 15, sk=1)
    b(s, 218, 522, 342, 564, 'Skip for now', 'grey', 13, sk=3)
    link(s, 32, 610, 'Already have an account?', 'Log in')
    return s

def m_login(s, err=False):
    o = 62 if err else 0
    m_card(s, 180, 585 + (40 if err else 0))
    if err: error_banner(s, 30, 202, 360, 250, 'Wrong email, phone or password.', 11)
    m_head(s, 214 + o, 'Log in', 'Use the email or phone you signed up with.')
    field(s, 32, 270 + o, 326, 'Email or phone', '+7 701 234 56 78')
    field(s, 32, 336 + o, 326, 'Password', '••••••' if err else '••••••••', err)
    yy = 410 + o
    if err: T(s, 32, yy, '! Check your password or reset it', 12, '#B00000'); yy += 18
    else: T(s, 358, yy, 'Forgot password?', 12, anchor='r', style='text-decoration:underline')
    by = yy + 22
    if err:
        b(s, 32, by, 162, by + 46, 'Try again', 'black', 15, sk=1); b(s, 178, by + 2, 338, by + 44, 'Forgot password?', 'grey', 13, sk=3)
    else:
        b(s, 32, by, 142, by + 46, 'Log in', 'black', 16, sk=1); b(s, 160, by + 2, 284, by + 44, 'Skip for now', 'grey', 13, sk=3)
        s.pill(32, by + 62, 190, by + 90, 'Preview error (demo)', '#D9D9D9', '#000', w=124)
    link(s, 32, by + (120 if not err else 80), 'New here?', 'Create an account')

def M6():
    s = m_base('MA6_Log_In', 'Welcome back', 230, 'p12', (240, 40, 390, 210)); m_login(s); return s
def M8():
    s = m_base('MA8_Sign_In_Error', 'Welcome back', 230, 'p12', (240, 40, 390, 210)); m_login(s, True); return s

def M7():
    s = m_base('MA7_Verify_Code', 'Check your phone', 270, 'p7', (262, 30, 390, 200))
    m_card(s, 180, 500)
    m_head(s, 214, 'Enter the code', 'We sent 6 digits to +7 701 234 56 78.')
    for i, ch in enumerate(['4', '8', '2', '', '', '']):
        x = 32 + i * 55; act = i == 3
        s.card(x, 268, x + 46, 326, 12, '#fff' if act else '#F0F0F0', 0, (4 if act else 3, '#f00' if act else '#000'), name=f'digit-{i+1}')
        if ch: T(s, x + 23, 297, ch, 26, anchor='c', cls='t sys')
    T(s, 32, 352, 'Didn’t get it? Resend in 0:42', 12, '#555')
    b(s, 32, 380, 152, 426, 'Confirm', 'black', 16, sk=1); b(s, 170, 382, 320, 424, 'Change number', 'grey', 13, sk=3)
    T(s, 32, 470, 'The code works for 10 minutes.', 11, '#777')
    return s

def M9():
    s = m_base('MA9_Forgot_Password', 'Forgot password', 260, 'p2', (270, 36, 390, 200))
    m_card(s, 180, 470)
    m_head(s, 214, 'Reset your password', 'We’ll send a code to your email or phone.')
    field(s, 32, 270, 326, 'Email or phone', '+7 701 234 56 78')
    b(s, 32, 348, 162, 394, 'Send code', 'black', 15, sk=1); b(s, 180, 350, 330, 392, 'Back to log in', 'grey', 13, sk=3)
    T(s, 32, 430, 'The code logs you in. Change the password in Account.', 11, '#777')
    return s

DESK = [D5, D6, D7, D8, D9]
PHONE = [M5, M6, M7, M8, M9]

if __name__ == '__main__':
    import os, sys
    os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
    from playwright.sync_api import sync_playwright
    ss = [f() for f in DESK + PHONE]
    os.makedirs('auth', exist_ok=True)
    open('auth/desk.html', 'w').write(page(ss[:5])); open('auth/phone.html', 'w').write(page(ss[5:]))
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for s in ss:
            open(f'auth/{s.name}.html', 'w').write(page([s]))
            pg = br.new_page(viewport={'width': s.W, 'height': s.H}); pg.goto('file://' + os.path.abspath(f'auth/{s.name}.html')); pg.wait_for_timeout(300)
            pg.locator('.pg').screenshot(path=f'auth/{s.name}.png'); pg.close()
        br.close()
    print('ok')
