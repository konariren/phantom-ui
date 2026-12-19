"""New flow screens 24-30, same style. 1x units unless noted."""
from gen import S, IMG, STAR_AR, K, prod_bg, info_card, S19, S23
import gen

def top(s):
    K0 = s.K; s.K = 1
    s.img('burger', 40, 19, 94, 55, name='burger'); s.img('logo', 662, 16, 776, 58, name='logo'); s.img('profile', 1362, 19, 1399, 56, name='profile')
    s.K = K0

def field(s, x, y, w, label, value, err=False):
    s.txt(x, y, label, size=14, color='#555')
    s.card(x, y + 14, x + w, y + 62, 14, '#F0F0F0', 0, (3, '#A00000' if err else '#000'), name=f'input-{label}')
    s.txt(x + 16, y + 38, value, size=19, cls='t sys')

def option(s, x, y, w, title, sub, sel):
    s.card(x, y, x + w, y + 70, 18, '#000' if sel else '#fff', 0, (3, '#000'), name=f'option-{title}')
    s.add(s.box(x + 16, y + 23, x + 40, y + 47, f'border-radius:50%;background:{"#f00" if sel else "#fff"};border:3px solid {"#fff" if sel else "#000"}', name='radio'))
    s.txt(x + 54, y + 26, title, size=18, color='#fff' if sel else '#000'); s.txt(x + 54, y + 50, sub, size=14, color='#bbb' if sel else '#555')

def checkout(err=False):
    s = S('25_Checkout_Payment_Error' if err else '24_Checkout', 1440, 900, 1); top(s)
    s.poly([(842, 76), (857, 76), (760, 900), (745, 900)], '#fff', 'stripe')
    s.poly([(857, 76), (1440, 76), (1440, 900), (760, 900)], '#f00', 'red')
    s.star(85, 865, 430); s.star(1360, 860, 410)
    s.title(80, 92, 430, 178, 'Checkout', -3)
    s.card(80, 190, 770, 735 if err else 700, 40, '#fff', -0.8, name='checkout-form')
    s.txt(112, 228, 'Delivery', size=24)
    field(s, 112, 258, 300, 'Full name', 'Baimyshev Amankhan'); field(s, 432, 258, 300, 'Phone', '+7 701 234 56 78')
    field(s, 112, 338, 300, 'City', 'Almaty'); field(s, 432, 338, 300, 'Address', 'Abay Ave 10, apt 25')
    option(s, 112, 420, 300, 'Courier · 1 500 ₸', 'Arrives in 2–3 days', True); option(s, 432, 420, 300, 'Pickup point · Free', 'Ready in 3–5 days', False)
    s.txt(112, 530, 'Payment', size=24)
    option(s, 112, 556, 196, 'Card', 'Ends in 1234', True); option(s, 324, 556, 196, 'Kaspi QR', 'Scan to pay', False); option(s, 536, 556, 196, 'Cash', 'On delivery', False)
    if err:
        s.card(110, 640, 735, 680, 20, '#fff', 0, (3, '#A00000'), name='card-error-hint')
        s.txt(128, 660, '! Card declined. Check the balance or pick Kaspi QR.', size=16, color='#B00000')
    s.txt(112, 705 if err else 668, 'We only use these details to deliver your order.', size=15, color='#555')
    # summary
    y0 = 140
    s.card(905, y0, 1360, 690 if err else 610, 40, '#fff', 1.2, name='order-summary')
    o = 0
    if err:
        s.card(930, y0 + 26, 1336, y0 + 110, 26, '#000', 1.2, (4, '#f00'), name='error-banner')
        s.pill(948, y0 + 42, 1010, y0 + 68, 'Error', '#f00', '#000', w=36)
        s.txt(1022, y0 + 55, 'Payment declined. You were not charged.', size=16, color='#fff', style='transform:rotate(1.2deg)')
        s.txt(948, y0 + 88, 'Try another card or pay with Kaspi QR.', size=15, color='#ddd', style='transform:rotate(1.2deg)')
        o = 100
    s.txt(935, y0 + 45 + o, 'Your order', size=26, style='transform:rotate(1.2deg)')
    s.card(935, y0 + 75 + o, 1025, y0 + 165 + o, 14, '#EDEDED', 1.2, name='thumb'); s.img('hoodie_sm', 942, y0 + 80 + o, 1018, y0 + 160 + o, 1.2, name='hoodie-thumb')
    s.txt(1042, y0 + 100 + o, 'Phantom Thief Hoodie', size=18, style='transform:rotate(1.2deg)'); s.txt(1042, y0 + 128 + o, 'Size M · 1 pc', size=15, color='#555', style='transform:rotate(1.2deg)')
    s.txt(1330, y0 + 128 + o, '18 900 ₸', size=18, anchor='r', style='transform:rotate(1.2deg)')
    for i, (a, b) in enumerate([('Items', '18 900 ₸'), ('Delivery', '1 500 ₸')]):
        s.txt(935, y0 + 205 + o + i * 34, a, size=17, color='#555'); s.txt(1330, y0 + 205 + o + i * 34, b, size=17, anchor='r', color='#555')
    s.card(935, y0 + 262 + o, 1330, y0 + 265 + o, 2, '#ccc', 1.2, name='divider')
    s.txt(935, y0 + 300 + o, 'Total', size=24); s.txt(1330, y0 + 300 + o, '20 400 ₸', size=30, anchor='r')
    s.btn(935, y0 + 345 + o, 1225, y0 + 405 + o, 'Try payment again' if err else 'Place order', 'black', (12, 12), w=170 if err else 118, sk=1)
    s.txt(935, y0 + 440 + o, 'By placing the order you agree to the terms.', size=13, color='#777')
    return s

def camera():
    s = S('26_Camera_Live', 1440, 900, 1); top(s)
    s.poly([(980, 76), (995, 76), (900, 900), (885, 900)], '#fff', 'stripe')
    s.poly([(995, 76), (1440, 76), (1440, 900), (900, 900)], '#f00', 'red')
    s.star(1360, 860, 410)
    s.add(s.box(80, 100, 860, 820, 'background:#111;border-radius:40px;overflow:hidden;border:4px solid #fff',
                f'<img class="a" alt="camera-feed" src="{IMG["photo"]}" style="left:0;top:-120px;width:100%;height:960px;object-fit:cover;opacity:0.85">', rot=-0.8, name='camera-view'))
    s.add(s.box(330, 150, 610, 770, 'border:4px dashed #fff;border-radius:140px 140px 30px 30px', rot=-0.8, name='body-guide'))
    s.pill(110, 130, 300, 172, '● Camera on', '#000', '#fff', w=120, border=(3, '#fff'))
    s.add(s.box(735, 125, 825, 215, 'background:#f00;border-radius:50%;border:4px solid #fff;color:#000;font-family:p5hatty;font-size:54px;line-height:1', '3', cls='a c', name='countdown'))
    s.pill(250, 740, 690, 790, 'Step back until your whole body fits the frame', '#fff', '#000', w=360)
    s.title(950, 120, 1360, 215, 'Strike a pose', -4)
    s.card(965, 245, 1360, 535, 36, '#fff', 1.2, name='tips-card')
    s.txt(995, 285, 'For the best fit', size=22, style='transform:rotate(1.2deg)')
    for i, t in enumerate(['1. Stand 2 m from the camera.', '2. Arms slightly away from your body.', '3. Plain background, even light.', '4. Wear something fitted.']):
        s.txt(995, 335 + i * 44, t, size=17, style='transform:rotate(1.2deg)')
    s.btn(965, 575, 1225, 645, 'Take photo', 'white', (14, 14), w=140, sk=1)
    s.btn(1245, 580, 1380, 640, 'Upload', 'grey', (12, 12), w=70, sk=3)
    s.txt(965, 690, 'The camera turns off when you leave this screen.', size=15, color='#000')
    return s

def empty_cart():
    s = S('27_Cart_Empty', 1440, 900, K); s.topbar(); prod_bg(s); s.stars(); info_card(s)
    s.add('<div class="a" data-name="dim" style="left:0;top:0;width:1440px;height:900px;background:rgba(0,0,0,0.7)"></div>')
    s.card(1622, 0, 2420, 1512, 0, '#fff', name='cart-drawer')
    s.txt(1680, 205, 'Cart (0)', w=168)
    s.card(1682, 290, 2360, 700, 50, '#fff', 0, (6, '#000', 'dashed'), name='empty-state')
    s.add(f'<img class="a" alt="falling-thief" src="{IMG["pose13"]}" style="left:{s.k(1890)}px;top:{s.k(320)}px;width:{s.k(260)}px;height:{s.k(200)}px;object-fit:contain">')
    s.txt(2021, 560, 'Your cart is empty', w=290, anchor='c'); s.txt(2021, 615, 'Nothing stolen yet. Find something that fits.', w=470, anchor='c', color='#555')
    s.btn(1683, 760, 2033, 845, 'Browse the drop', 'black', (15, 17), w=205, sk=1)
    return s

def size_guide():
    s = S19(); s.name = '28_Size_Guide'
    s.add('<div class="a" data-name="dim" style="left:0;top:0;width:1440px;height:900px;background:rgba(0,0,0,0.7)"></div>')
    K0 = s.K; s.K = 1
    s.card(374, 134, 1084, 794, 44, '#f00', 0, name='modal-slab'); s.card(360, 120, 1070, 780, 44, '#fff', 0, (4, '#000'), name='size-guide-modal')
    s.title(390, 140, 720, 230, 'Size guide', -3)
    s.add(s.box(1000, 145, 1040, 185, 'background:#000;border-radius:50%;color:#fff;font-family:p5hatty;font-size:22px;line-height:1', '✕', cls='a c', name='close'))
    s.txt(400, 262, 'Phantom Thief Hoodie · measurements in cm, garment laid flat', size=16, color='#555')
    cols = [400, 560, 720, 880]; heads = ['Size', 'Chest', 'Length', 'Shoulders']
    for x, h in zip(cols, heads): s.txt(x + 10, 308, h, size=17, color='#555')
    rows = [('S', '100', '68', '44'), ('M', '106', '71', '46'), ('L', '112', '74', '48'), ('XL', '118', '77', '50')]
    for i, r in enumerate(rows):
        y = 335 + i * 64
        sel = r[0] == 'M'
        s.card(396, y, 1034, y + 54, 16, '#f00' if sel else ('#F2F2F2' if i % 2 == 0 else '#fff'), 0, (3, '#000') if sel else None, name=f'row-{r[0]}')
        for x, v in zip(cols, r): s.txt(x + 10, y + 27, v, size=22 if x == 400 else 20)
    s.pill(400, 610, 720, 646, 'Your fit: M · based on your try-on', '#000', '#fff', w=260)
    s.txt(400, 680, 'It runs oversized. Between sizes? Take the smaller one.', size=17)
    s.btn(400, 710, 580, 762, 'Got it', 'black', (10, 10), w=70, sk=1)
    s.K = K0
    return s

def delete_confirm():
    s = S23(); s.name = '29_Delete_Data_Confirm'
    s.add('<div class="a" data-name="dim" style="left:0;top:0;width:1440px;height:900px;background:rgba(0,0,0,0.7)"></div>')
    K0 = s.K; s.K = 1
    s.card(394, 194, 1064, 704, 44, '#f00', 0, name='modal-slab'); s.card(380, 180, 1050, 690, 44, '#fff', 0, (4, '#000'), name='delete-modal')
    s.title(410, 200, 820, 290, 'Delete everything?', -3)
    for i, t in enumerate(['This removes your saved looks, body measurements', 'and account details. It can’t be undone.']):
        s.txt(412, 330 + i * 32, t, size=19)
    s.card(410, 400, 1020, 470, 20, '#000', 0, (3, '#f00'), name='warning')
    s.txt(432, 435, '3 saved looks · 175 cm · M · amankhan.b@example.com', size=16, color='#fff')
    s.txt(412, 505, 'Type DELETE to confirm', size=14, color='#555')
    s.card(412, 520, 1018, 568, 14, '#F0F0F0', 0, (3, '#000'), name='input-confirm'); s.txt(428, 544, 'DELETE', size=19, cls='t sys')
    s.btn(412, 600, 662, 655, 'Delete my data', 'red', (10, 10), w=150, sk=1, slabc='#000')
    s.btn(684, 602, 834, 652, 'Cancel', 'grey', (10, 10), w=70, sk=3)
    s.K = K0
    return s

def not_found():
    s = S('30_Error_404', 1440, 900, 1); top(s)
    s.poly([(0, 600), (1440, 430), (1440, 446), (0, 616)], '#fff', 'stripe')
    s.poly([(0, 616), (1440, 446), (1440, 900), (0, 900)], '#f00', 'red')
    s.star(85, 865, 430)
    s.add(f'<img class="a" alt="pose-02" src="{IMG["pose02"]}" style="left:930px;top:500px;width:400px;height:400px;object-fit:contain">')
    s.title(80, 130, 760, 300, 'Page not found', -5)
    s.txt(90, 345, 'This page was stolen. Probably by us.', size=30, color='#fff')
    s.txt(90, 390, 'Error 404 · the link is old or broken.', size=18, color='#999')
    s.btn(90, 470, 330, 535, 'Back to home', 'white', (14, 14), w=140, sk=1)
    s.btn(355, 475, 555, 530, 'See the drop', 'grey', (12, 12), w=118, sk=3)
    return s

NEW = [lambda: checkout(False), lambda: checkout(True), camera, empty_cart, size_guide, delete_confirm, not_found]
