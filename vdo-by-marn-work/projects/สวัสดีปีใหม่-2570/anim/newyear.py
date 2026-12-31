# คลิป "สวัสดีปีใหม่ 2570" — บ้านส่งของเกาหลี (9:16, ~23 วิ)
# รัน (จากโฟลเดอร์โปรเจกต์): /root/voxcpm/.venv/bin/python anim/voice.py build/ แล้ว python3 anim/newyear.py build/ [--still t]
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(WORK, 'characters')); sys.path.insert(0, os.path.join(WORK, 'styles'))
from charlib import draw_character, CAST
import sound_kit as K

D = sys.argv[1] if len(sys.argv) > 1 else 'build/'
W, H, FPS = 1080, 1920, 30
V = json.load(open(D + 'voice.json', encoding='utf-8'))
# ---------- เวลา (วินาที) ----------
T_L1, T_L2 = 3.8, 6.5
T_S3 = 8.5; T_L3 = 8.9; T_L4 = T_L3 + V['l3']['dur'] + 0.35
T_S4 = T_L4 + V['l4']['dur'] + 0.35; T_L5 = T_S4 + 0.45
DUR = round(T_L5 + V['l5']['dur'] + 2.0, 2)

NAVY, RED, WHITE, GOLD, INK = (20, 34, 74), (200, 30, 45), (255, 255, 255), (255, 206, 84), (22, 20, 28)

# ---------- ฟอนต์: ไทยใช้ Kanit thai, ตัวเลข/อังกฤษใช้ Kanit latin, เกาหลีใช้ WenQuanYi ----------
_fc = {}
def font(kind, w, z):
    k = (kind, w, z)
    if k not in _fc:
        if kind == 'ko': _fc[k] = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', z)
        else: _fc[k] = ImageFont.truetype(f'{HERE}/fonts/kanit-{kind}-{w}-normal.woff', z, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

def runs(s):
    out = []
    for ch in s:
        o = ord(ch); kind = 'ko' if 0xAC00 <= o <= 0xD7AF or 0x3130 <= o <= 0x318F else ('thai' if 0x0E00 <= o <= 0x0E7F else 'latin')
        if out and out[-1][0] == kind: out[-1][1] += ch
        else: out.append([kind, ch])
    return out

def text(img, s, cx, cy, z, fill=WHITE, w=800, stroke=0, sfill=INK, alpha=1.0, scale=1.0):
    """วางข้อความผสมไทย/ตัวเลข/เกาหลี กึ่งกลางที่ (cx, cy)"""
    if alpha <= 0.01: return
    z = max(8, int(z * scale)); rs = runs(s)
    widths = [font(k, w, z).getlength(t) for k, t in rs]; tw = sum(widths) + 2 * stroke
    lay = Image.new('RGBA', (int(tw) + 4 * stroke + 20, int(z * 1.9) + 4 * stroke), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x = 2 * stroke + 10
    for (k, t), wd in zip(rs, widths):
        d.text((x, z * 0.95 + 2 * stroke), t, font=font(k, w, z), fill=fill, anchor='ls', stroke_width=stroke, stroke_fill=sfill); x += wd
    if alpha < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def pop_in(t, t0, d=0.35):
    x = (t - t0) / d
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 0.18 * math.sin(x * math.pi) * (1 - x) + (ease(x) - 1)

# ---------- ฉากพื้นหลัง (สร้างครั้งเดียว) ----------
def sky(top, bot, stars=True, seed=1):
    a = np.linspace(0, 1, H)[:, None, None]
    g = (np.array(top)[None, None] * (1 - a) + np.array(bot)[None, None] * a) * np.ones((H, W, 1))
    im = Image.fromarray(g.astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(im)
    if stars:
        r = np.random.default_rng(seed)
        for _ in range(140):
            x, y, s = r.integers(0, W), r.integers(0, int(H * 0.62)), r.uniform(1, 3.2)
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 240, int(r.uniform(90, 230))))
    return im

def skyline(im, col=(14, 16, 40)):
    d = ImageDraw.Draw(im); g = 1500
    d.rectangle((0, g, W, H), fill=col)
    # ซ้าย: หลังคาวัดไทย (ช่อฟ้า) + บ้าน
    d.polygon([(40, g), (150, g - 170), (260, g)], fill=col); d.polygon([(110, g - 150), (150, g - 300), (190, g - 150)], fill=col)
    d.line([(150, g - 300), (150, g - 360)], fill=col, width=8); d.polygon([(60, g - 60), (240, g - 60), (150, g - 140)], fill=col)
    d.rectangle((280, g - 120, 420, g), fill=col); d.polygon([(265, g - 120), (435, g - 120), (350, g - 200)], fill=col)
    # ขวา: ตึกโซล + หอคอยกลางเมือง
    for x0, h0 in [(560, 260), (650, 380), (740, 300), (930, 230), (1010, 330)]:
        d.rectangle((x0, g - h0, x0 + 80, g), fill=col)
    d.polygon([(800, g), (880, g - 170), (960, g)], fill=col)
    d.rectangle((872, g - 560, 888, g - 160), fill=col); d.ellipse((850, g - 600, 910, g - 520), fill=col); d.line([(880, g - 600), (880, g - 700)], fill=col, width=6)
    # หน้าต่างไฟ
    r = np.random.default_rng(4)
    for x0, h0 in [(560, 260), (650, 380), (740, 300), (930, 230), (1010, 330), (280, 120)]:
        for yy in range(g - h0 + 25, g - 20, 34):
            for xx in range(x0 + 12, x0 + 70, 22):
                if r.random() < 0.45: d.rectangle((xx, yy, xx + 10, yy + 14), fill=(255, 214, 120, 200))
    return im

BG_NIGHT = skyline(sky((12, 10, 42), (58, 36, 92)))
BG_WARM = sky((70, 30, 60), (190, 100, 60), stars=False)
VIG = Image.new('L', (W, H), 0); ImageDraw.Draw(VIG).ellipse((-300, -200, W + 300, H + 200), fill=255)
VIG = VIG.filter(ImageFilter.GaussianBlur(220)); VIG_RGBA = Image.new('RGBA', (W, H), (8, 6, 20, 255)); VIG_RGBA.putalpha(VIG.point(lambda v: int((255 - v) * 0.75)))
GRAIN = [Image.fromarray((np.random.default_rng(i).normal(0, 9, (H // 2, W // 2))).clip(-30, 30).astype(np.int16).__add__(128).astype(np.uint8)).resize((W, H)) for i in range(6)]

LOGO = Image.open(os.path.join(WORK, 'business', 'logo.jpg')).convert('RGBA').resize((520, 520), Image.LANCZOS)
_m = Image.new('L', (520, 520), 0); ImageDraw.Draw(_m).ellipse((0, 0, 519, 519), fill=255); LOGO.putalpha(_m)

# ---------- พลุ ----------
COLS = [(255, 206, 84), (255, 90, 90), (120, 200, 255), (255, 255, 255), (255, 140, 220), (140, 255, 170)]
def bursts():
    r = np.random.default_rng(11); out = [(3.35, 540, 620, 0)]
    t = 3.9
    while t < DUR:
        out.append((t, r.integers(160, 920), r.integers(260, 900), r.integers(len(COLS)))); t += r.uniform(0.35, 0.8) if t < T_S3 or t > T_S4 else r.uniform(1.4, 2.2)
    return out
BURSTS = bursts()
def fireworks(im, t, scale=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (t0, x, y, ci) in enumerate(BURSTS):
        if t < t0 - 0.6 or t > t0 + 1.8: continue
        col = COLS[ci]
        if t < t0:  # หางพลุพุ่งขึ้น
            p = (t - (t0 - 0.6)) / 0.6; yy = H - 300 - (H - 300 - y) * ease(p)
            d.ellipse((x - 5, yy - 5, x + 5, yy + 5), fill=(255, 240, 200, 255)); d.line([(x, yy), (x, yy + 60)], fill=(255, 220, 160, 120), width=4); continue
        a = min(1.0, max(0.0, (t - t0) / 1.8)); n = 44; R = (260 if i == 0 else 190) * scale * ease(min(1, a * 1.6))
        for k in range(n):
            ang = 2 * math.pi * k / n + i
            px, py = x + R * math.cos(ang), y + R * math.sin(ang) + 120 * a * a
            s = max(1, 7 * (1 - a)); al = int(255 * (1 - a) ** 1.3)
            d.ellipse((px - s, py - s, px + s, py + s), fill=col + (al,))
            d.line([(px, py), (x + R * 0.8 * math.cos(ang), y + R * 0.8 * math.sin(ang) + 100 * a * a)], fill=col + (al // 2,), width=3)
    glow = lay.filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(glow); im.alpha_composite(lay)

# ---------- ตัวละคร ----------
def people(im, t, names, ground, height, xs, faces=None, wave=True):
    d = ImageDraw.Draw(im)
    for i, (nm, x) in enumerate(zip(names, xs)):
        bob = 8 * math.sin(t * 5 + i)
        draw_character(d, x, ground + bob, height, CAST[nm], pose='wave' if wave else 'stand', t=t + i * 0.3, face=(faces or {}).get(nm, 'laugh' if int(t * 2 + i) % 3 == 0 else 'smile'))

def parcel(d, x, y, s, rot=0.0):
    c, sn = math.cos(rot), math.sin(rot)
    P = lambda dx, dy: (x + dx * c - dy * sn, y + dx * sn + dy * c)
    d.polygon([P(-s, -s * 0.75), P(s, -s * 0.75), P(s, s * 0.75), P(-s, s * 0.75)], fill=(205, 150, 90), outline=INK, width=5)
    d.line([P(0, -s * 0.75), P(0, s * 0.75)], fill=(240, 220, 170), width=int(s * 0.22))
    hx, hy = P(0, -s * 0.1); hs = s * 0.32  # หัวใจบนกล่อง
    d.ellipse((hx - hs, hy - hs * 0.9, hx, hy + hs * 0.1), fill=RED); d.ellipse((hx, hy - hs * 0.9, hx + hs, hy + hs * 0.1), fill=RED)
    d.polygon([(hx - hs * 0.98, hy - hs * 0.25), (hx + hs * 0.98, hy - hs * 0.25), (hx, hy + hs)], fill=RED)

def house(d, x, y, s, flag):
    d.rectangle((x - s, y - s * 0.8, x + s, y + s * 0.6), fill=(250, 240, 225), outline=INK, width=6)
    d.polygon([(x - s * 1.25, y - s * 0.75), (x + s * 1.25, y - s * 0.75), (x, y - s * 1.6)], fill=RED if flag == 'th' else NAVY, outline=INK, width=6)
    d.rectangle((x - s * 0.25, y, x + s * 0.25, y + s * 0.6), fill=(150, 100, 60), outline=INK, width=4)
    d.rectangle((x - s * 0.8, y - s * 0.5, x - s * 0.4, y - s * 0.1), fill=(255, 214, 120), outline=INK, width=4)
    d.rectangle((x + s * 0.4, y - s * 0.5, x + s * 0.8, y - s * 0.1), fill=(255, 214, 120), outline=INK, width=4)

# ---------- ซับไตเติล: วลีสั้น 2–4 คำ ----------
SUBS = []
def add_sub(t0, dur, phrases):
    tot = sum(len(p) for p in phrases); t = t0
    for p in phrases:
        d = dur * len(p) / tot; SUBS.append((t, t + d, p)); t += d
add_sub(T_L1, V['l1']['dur'], ['สวัสดีปีใหม่ 2570 ครับ'])
add_sub(T_L2, V['l2']['dur'], ['สวัสดีปีใหม่ ขอให้โชคดีมาก ๆ นะ'])
add_sub(T_L3, V['l3']['dur'], ['ขอบคุณทุกครอบครัว', 'ที่ไว้ใจให้เรา', '*ส่งความคิดถึง', 'ข้ามระหว่างไทยกับเกาหลี', 'ตลอดปีที่ผ่านมา'])
add_sub(T_L4, V['l4']['dur'], ['ขอให้ปีใหม่นี้', 'ทุกคน*สุขภาพแข็งแรง', 'และได้อยู่ใกล้คนที่รัก'])
add_sub(T_L5, V['l5']['dur'], ['จากใจ บ้านส่งของเกาหลี'])
def subtitle(im, t):
    for t0, t1, p in SUBS:
        if t0 <= t < t1 + 0.12:
            if '*' in p:  # คำหลัง * เป็นคำเน้นสีเหลือง
                a, b = p.split('*')
                if a.strip():
                    text(im, a.strip(), W / 2, 1600, 70, stroke=9); text(im, b, W / 2, 1700, 70, fill=GOLD, stroke=9)
                else:
                    text(im, b, W / 2, 1640, 70, fill=GOLD, stroke=9)
            else:
                text(im, p, W / 2, 1640, 70, stroke=9)
            return

# ---------- เฟรม ----------
def frame(t):
    cam = 1.0
    if t < T_S3:  # ฉาก 1–2: กลางคืน นับถอยหลัง + พลุ
        im = BG_NIGHT.copy(); cam = 1.0 + 0.05 * (t / T_S3)
        fireworks(im, t)
        for k, n in enumerate(['3', '2', '1']):
            t0 = 0.3 + k
            if t0 <= t < t0 + 1.0:
                text(im, n, W / 2, 760, 420, fill=GOLD, stroke=14, scale=pop_in(t, t0, 0.25), alpha=1 - max(0, (t - t0 - 0.75) / 0.25))
        if t < 3.3: text(im, 'คืนข้ามปี', W / 2, 330, 64, fill=WHITE, w=600, stroke=8, alpha=min(1, t / 0.4))
        if t >= 3.35:
            s = pop_in(t, 3.35, 0.4)
            text(im, 'สวัสดีปีใหม่', W / 2, 330, 120, fill=WHITE, stroke=12, scale=s)
            text(im, '2570', W / 2, 520, 230, fill=GOLD, stroke=14, scale=pop_in(t, 3.55, 0.4))
        if t >= T_L2 - 0.2:
            text(im, '새해 복 많이 받으세요', W / 2, 700, 76, fill=(255, 235, 235), w=800, stroke=8, scale=pop_in(t, T_L2 - 0.2, 0.3))
        if t >= 3.35:
            rise = ease((t - 3.35) / 0.6)
            people(im, t, ['ยายบุญมี', 'น้องข้าวหอม', 'มินจุน', 'ป้าซุนจา'], 1500 + 260 * (1 - rise), 520, [210, 420, 650, 880])
    elif t < T_S4:  # ฉาก 3: ส่งความคิดถึงข้ามประเทศ (แสงส้มอุ่น)
        lt = t - T_S3; im = BG_WARM.copy(); d = ImageDraw.Draw(im); cam = 1.04 - 0.04 * min(1, lt / (T_S4 - T_S3))
        house(d, 230, 930, 130, 'th'); house(d, 850, 930, 130, 'ko')
        text(im, 'ไทย', 230, 1090, 64, stroke=8); text(im, 'เกาหลี', 850, 1090, 64, stroke=8)
        # เส้นโค้งระหว่างสองบ้าน + กล่องหัวใจลอยไปมา
        pts = [(230 + 620 * u, 750 - 330 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 40)]
        for a, b in zip(pts[::2], pts[1::2]): d.line([a, b], fill=(255, 240, 210), width=6)
        for k in range(3):
            u = ((lt * 0.28 + k / 3) % 1.0); rev = k % 2 == 1; uu = 1 - u if rev else u
            x, y = 230 + 620 * uu, 750 - 330 * math.sin(math.pi * uu)
            parcel(d, x, y, 58, rot=0.25 * math.sin(lt * 3 + k))
        if t >= T_L4 - 0.2:  # ครอบครัวโบกมือ + หัวใจลอย
            people(im, t, ['ตาสมชาย', 'ยายบุญมี', 'น้องภูมิ'], 1545, 400, [250, 470, 680], wave=True)
            people(im, t, ['พี่แนน'], 1545, 410, [880], wave=True)
            r = np.random.default_rng(5)
            for k in range(14):
                hx = r.uniform(80, 1000); sp = r.uniform(80, 160); hy = 1500 - ((t - T_L4) * sp + r.uniform(0, 900)) % 1300
                parcel_heart = ImageDraw.Draw(im); s = r.uniform(14, 26)
                parcel_heart.ellipse((hx - s, hy - s, hx, hy), fill=(255, 120, 140, 200)); parcel_heart.ellipse((hx, hy - s, hx + s, hy), fill=(255, 120, 140, 200))
                parcel_heart.polygon([(hx - s, hy - s * 0.4), (hx + s, hy - s * 0.4), (hx, hy + s)], fill=(255, 120, 140, 200))
        text(im, 'ขอบคุณที่ไว้ใจเรา', W / 2, 250, 92, fill=WHITE, stroke=10, scale=pop_in(t, T_S3 + 0.2, 0.35))
        text(im, 'ตลอดปี 2569', W / 2, 365, 70, fill=GOLD, stroke=8, scale=pop_in(t, T_S3 + 0.5, 0.35))
    else:  # ฉาก 4: การ์ดท้ายคลิป โลโก้ + ช่องทางติดต่อ
        lt = t - T_S4; im = Image.new('RGBA', (W, H), NAVY + (255,))
        a = np.linspace(0, 1, H)[:, None, None]; g = (np.array((16, 28, 64)) * (1 - a) + np.array((36, 54, 110)) * a) * np.ones((H, W, 1))
        im = Image.fromarray(g.astype(np.uint8)).convert('RGBA'); fireworks(im, t, scale=0.8)
        s = pop_in(t, T_S4, 0.45); lg = LOGO.resize((max(1, int(520 * s)),) * 2)
        ImageDraw.Draw(im).ellipse((W / 2 - 280 * s, 760 - 280 * s, W / 2 + 280 * s, 760 + 280 * s), fill=WHITE)
        im.alpha_composite(lg, (int(W / 2 - lg.width / 2), int(760 - lg.height / 2)))
        text(im, 'สวัสดีปีใหม่ 2570', W / 2, 330, 96, fill=GOLD, stroke=10, scale=pop_in(t, T_S4 + 0.15, 0.35))
        text(im, 'บ้านส่งของเกาหลี', W / 2, 1140, 100, fill=WHITE, stroke=10, scale=pop_in(t, T_S4 + 0.35, 0.35))
        text(im, 'ส่งง่าย • ถึงไว • ไว้ใจเรา', W / 2, 1265, 58, fill=GOLD, w=600, stroke=6, alpha=min(1, max(0, (lt - 0.5) / 0.3)))
        if lt > 0.8:
            al = min(1, (lt - 0.8) / 0.3); ImageDraw.Draw(im).rounded_rectangle((150, 1360, 930, 1470), 55, fill=RED + (int(255 * al),))
            text(im, 'Facebook: บ้านส่งของเกาหลี', W / 2, 1415, 54, w=600, alpha=al)
    subtitle(im, t)
    if cam != 1.0:
        cw, ch = int(W / cam), int(H / cam); im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
    im.alpha_composite(VIG_RGBA)
    out = im.convert('RGB')
    gr = GRAIN[int(t * FPS) % len(GRAIN)]
    out = Image.fromarray(np.clip(np.asarray(out, np.int16) + (np.asarray(gr, np.int16)[..., None] - 128) // 2, 0, 255).astype(np.uint8))
    return out

# ---------- เสียง: ดนตรี + เอฟเฟกต์ + พากย์ ----------
def audio():
    mus, fx, amb = K.Track(DUR), K.Track(DUR), K.Track(DUR)
    K.music_bed(mus, 'tense', 0, 3.3, bar=1.0, a=0.12)
    K.music_bed(mus, 'hope', 3.3, T_S3, bar=2.4, a=0.22, melody=[(72, 3.4), (76, 3.9), (79, 4.4), (84, 5.0)])
    K.music_bed(mus, 'warm', T_S3, T_S4, bar=2.4, a=0.2, melody=[(72 + [0, 4, 7, 12][k % 4], T_S3 + 0.6 * k) for k in range(0, int((T_S4 - T_S3) / 0.6), 2)])
    K.music_bed(mus, 'hope', T_S4, DUR, bar=2.4, a=0.22, melody=[(79, T_S4 + 0.1), (84, T_S4 + 0.5)])
    for k in range(3): fx.add(K.tick(0.9), 0.3 + k); fx.add(K.thud(0.8), 0.3 + k)
    fx.add(K.riser(1.0, 0.6), 2.3)
    for t0, x, y, ci in BURSTS:
        fx.add(K.whoosh(0.5, 0.25, up=True), max(0, t0 - 0.6), pan=(x / W - 0.5))
        fx.add(K.hit(0.55 if t0 < 3.5 else 0.3), t0, pan=(x / W - 0.5))
        for j in range(4): fx.add(K.pop(0.15, 1200 + 300 * j), t0 + 0.15 + 0.09 * j, pan=(x / W - 0.5))
    fx.add(K.whoosh(0.35, 0.6), T_S3 - 0.2); fx.add(K.whoosh(0.35, 0.6), T_S4 - 0.2); fx.add(K.ding(0.7), T_S4 + 0.3)
    voices = [(D + 'l1.wav', T_L1), (D + 'l2.wav', T_L2), (D + 'l3.wav', T_L3), (D + 'l4.wav', T_L4), (D + 'l5.wav', T_L5)]
    K.mix(D, DUR, mus, fx, amb, voices, D + 'mix.wav')

if __name__ == '__main__':
    if '--still' in sys.argv:
        for s in sys.argv[sys.argv.index('--still') + 1:]:
            frame(float(s)).save(f'{D}still_{s}.jpg', quality=88)
        sys.exit()
    audio()
    n = int(DUR * FPS)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', D + 'mix.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                          '-shortest', '-movflags', '+faststart', D + 'newyear.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 90 == 0: print(f'{i}/{n}', flush=True)
    p.stdin.close(); p.wait(); print('done', DUR, 's')
