# ชุดเสียงกลาง "สไตล์หลัก-เล่าเรื่องอารมณ์" — ใช้ซ้ำได้ทุกคลิป
# ค่าตั้งต้นมาจากการวัดคลิปต้นแบบ (ดู styles/เสียง-ดนตรี-เอฟเฟกต์.md):
#   ดนตรีรองพื้นไม่เคยหยุด · ใต้เสียงพากย์ต่ำกว่าเสียงพูด ~7 dB · ช่วงไม่มีคนพูดดนตรีดันขึ้นมาเหลือต่ำกว่า ~3 dB
#   คีย์ไมเนอร์ ~80% ของเวลา · เปลี่ยนเพลง/อารมณ์ ~2 ครั้งต่อนาที · ความดัง -14 LUFS, ช่วงความดัง (LRA) ~3, พีคไม่เกิน -1.5 dBTP
# สร้างเสียงทุกชิ้นเองด้วยโค้ด (ไม่ใช้เพลง/เสียงของคนอื่น) → ไม่ติดลิขสิทธิ์
import numpy as np, subprocess, wave
SR = 48000
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
_rng = np.random.default_rng(7)

def X(d): return np.arange(int(d * SR)) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def env(x, a, r, d):  # เฟดเข้า a วิ / เฟดออก r วิ
    return np.minimum(1, x / max(a, 1e-3)) * np.minimum(1, (d - x) / max(r, 1e-3)).clip(0)

class Track:
    """ราง 1 ราง สเตอริโอ (L,R) — add(เสียง, เวลาเริ่ม, gain, pan -1..1)"""
    def __init__(s, dur): s.n = int(dur * SR); s.b = np.zeros((2, s.n))
    def add(s, x, t, g=1.0, pan=0.0):
        x = np.atleast_2d(x)
        if x.shape[0] == 1: x = np.vstack([x[0] * np.sqrt((1 - pan) / 2) * 1.414, x[0] * np.sqrt((1 + pan) / 2) * 1.414])
        i0 = int(t * SR); i1 = min(s.n, i0 + x.shape[1])
        if i1 > i0 >= 0: s.b[:, i0:i1] += g * x[:, :i1 - i0]

# ---------------- ดนตรี ----------------
MOODS = {  # คอร์ด (โน้ต MIDI) ต่ออารมณ์ — คีย์ไมเนอร์เป็นหลักตามต้นแบบ
    'lonely':  [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 61]],   # Dm–Bb–C–A  เหงา/คิดถึง
    'tense':   [[50, 57, 62, 63], [50, 56, 62, 65], [49, 56, 61, 64], [50, 57, 62, 63]],   # Dm แบบลุ้น โน้ตครึ่งเสียง
    'warm':    [[48, 55, 60, 64, 67], [45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [43, 50, 55, 59, 62]],  # C–Am–F–G อบอุ่น/หายคิดถึง
    'hope':    [[41, 48, 53, 57, 60], [43, 50, 55, 59], [45, 52, 57, 60, 64], [48, 55, 60, 64, 67]],  # F–G–Am–C ฮึดสู้
}
def pad(chord, d, a=1.0, bright=0.0):
    """แพดยาวต่อเนื่อง (สองเสียงเพี้ยนนิด ๆ ให้กว้าง) — ตัวรองพื้นที่ต้นแบบไม่เคยปล่อยให้เงียบ"""
    x = X(d); L = np.zeros(len(x)); R = np.zeros(len(x))
    for m in chord:   # ฮาร์โมนิกแบบเครื่องสาย (1/h) → มีเนื้อเสียงช่วง 400 Hz–3 kHz แบบต้นแบบ ไม่อู้อี้
        f = NOTE(m)
        for h in range(1, 7):
            g = (1 / h) * (0.7 + 0.3 * bright) ** (h - 1)
            L += g * np.sin(2 * np.pi * f * h * x * 0.997 + h)
            R += g * np.sin(2 * np.pi * f * h * x * 1.003 + 2 * h)
    sw = 1 + 0.15 * np.sin(2 * np.pi * 0.25 * x)          # หายใจเข้าออกช้า ๆ
    e = env(x, 0.9, 0.9, d) * sw * a / len(chord)
    return np.vstack([lp(L, 6) * e, lp(R, 6) * e])
def drone(m, d, a=1.0):
    x = X(d); s = np.sin(2 * np.pi * NOTE(m) * x) + 0.4 * np.sin(2 * np.pi * NOTE(m + 12) * x)
    return s * env(x, 1.5, 1.5, d) * a
def pluck(m, d=0.9, a=1.0):
    x = X(d); f = NOTE(m)
    return a * (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 4) * (1 - np.exp(-x * 400))
def music_bed(tr, mood, t0, t1, bar=2.4, melody=None, a=0.22):
    """วางคอร์ดต่อกันแบบซ้อนกันนิด ๆ ให้ไม่มีรอยต่อ + เบสต่ำ + (ถ้ามี) ทำนองดีดเบา ๆ"""
    ch = MOODS[mood]; t = t0; i = 0
    while t < t1:
        d = min(bar + 0.9, t1 - t + 0.9)
        tr.add(pad(ch[i % len(ch)], d, a, bright=0.4 if mood in ('warm', 'hope') else 0.0), t - 0.45 if t > t0 else t)
        tr.add(drone(ch[i % len(ch)][0] - 12, d, a * 0.25), t - 0.45 if t > t0 else t)
        t += bar; i += 1
    for k, (m, tm) in enumerate(melody or []):
        tr.add(pluck(m, a=a * 0.5), tm, pan=0.25 * (-1) ** k)

# ---------------- เอฟเฟกต์ (SFX) ----------------
def whoosh(d=0.35, a=1.0, up=True):
    """ลมวูบตอนเปลี่ยนฉาก — วางให้จบ 'ตรง' จุดตัด"""
    x = X(d); z = _rng.normal(0, 1, len(x)); c = np.cumsum(np.insert(z, 0, 0)); i = np.arange(len(x))
    kk = ((3 + 25 * (x / d)) if up else (28 - 25 * (x / d))).astype(int); lo = np.maximum(0, i - kk)
    s = ((c[i + 1] - c[lo]) / (i + 1 - lo) + 0.12 * z) * np.sin(np.pi * x / d) ** 2
    return a * 0.6 * s
def riser(d=1.5, a=1.0):
    """เสียงไต่ขึ้น (ก่อนจุดสำคัญ) — นอยส์+โทนไต่ความถี่ ดังขึ้นเรื่อย ๆ แล้วตัดฉับ"""
    x = X(d); k = x / d
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * k ** 2) / SR)
    nz = lp(_rng.normal(0, 1, len(x)), 3) * 0.5
    return a * 0.35 * (tone * 0.6 + nz) * k ** 2.2
def hit(a=1.0):
    """เสียงกระแทก/สติงเกอร์ ตอนอารมณ์เปลี่ยน — บูมต่ำ + ฉาบนอยส์สั้น + หางเสียงก้อง"""
    x = X(1.6); boom = np.sin(2 * np.pi * (70 - 30 * np.minimum(x, 0.4) / 0.4) * x) * np.exp(-x * 4)
    nz = _rng.normal(0, 1, len(x)) * np.exp(-x * 9) * 0.35
    tail = lp(_rng.normal(0, 1, len(x)), 12) * np.exp(-x * 2.2) * 0.25
    return a * (boom + nz + tail) * 0.55
def thud(a=1.0):
    """ตุบเบา ๆ ตอนซูมเข้า/วางของ"""
    x = X(0.25); return a * 0.6 * np.sin(2 * np.pi * (95 - 45 * x / 0.25) * x) * np.exp(-x * 18)
def pop(a=1.0, f=900):
    """ป๊อป ตอนตัวหนังสือ/ป้ายเด้งขึ้น"""
    x = X(0.12); return a * 0.35 * np.sin(2 * np.pi * (f + 1800 * x) * x) * np.exp(-x * 40)
def ding(a=1.0):
    x = X(1.0); return a * 0.25 * sum(np.exp(-x * 4) * np.sin(2 * np.pi * f * x) for f in (1319, 1760))
def heartbeat(a=1.0):
    x = X(0.6); b = lambda t0: np.sin(2 * np.pi * 52 * (x - t0)) * np.exp(-np.maximum(0, x - t0) * 22) * (x >= t0)
    return a * 0.7 * (b(0) + 0.7 * b(0.22))
def tick(a=1.0):
    x = X(0.03); return a * 0.3 * np.sin(2 * np.pi * 2600 * x) * np.exp(-x * 200)
def buzz(d=0.8, a=1.0):
    x = X(d); return a * 0.4 * np.sin(2 * np.pi * 170 * x) * (np.sin(2 * np.pi * 28 * x) > 0) * ((x < d * 0.4) | (x > d * 0.55))
def paper(d=1.2, a=1.0):
    x = X(d); return a * 0.25 * lp(_rng.normal(0, 1, len(x)), 3) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 3.1 * x))) * np.sin(np.pi * x / d)
def room_tone(d, a=1.0, hum=58):
    """เสียงห้อง/บรรยากาศ — ไม่ปล่อยให้เงียบสนิท (ต้นแบบเงียบ < 1% ของเวลา)"""
    x = X(d); nz = _rng.normal(0, 1, len(x)); z = (lp(nz, 10) - lp(nz, 160)) * 0.6   # ลมห้องช่วงกลาง ไม่อื้อ
    return np.vstack([a * (z + 0.08 * np.sin(2 * np.pi * hum * x)), a * (np.roll(z, 900) + 0.08 * np.sin(2 * np.pi * hum * x))])
def breath(d=0.28, a=1.0):
    x = X(d); z = _rng.normal(0, 1, len(x)); z = lp(z, 6) - lp(z, 60)
    return a * 0.035 * z * np.sin(np.pi * x / d) ** 2

# ---------------- มิกซ์ ----------------
def save(path, st):
    st = np.clip(st, -1, 1); w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.int16(st.T * 32767).tobytes()); w.close()
def norm(st, peak):
    m = np.max(np.abs(st)); return st / m * peak if m > 0 else st
VOICE_EQ='highpass=f=110,equalizer=f=200:t=q:w=1:g=-4,equalizer=f=3500:t=q:w=1.2:g=2.5'  # ลดทุ้มอื้อ (เราทุ้มเกินต้นแบบ ~6 dB) เพิ่มความใส
def mix(D, dur, music, sfx, amb, voices, out_wav):
    """voices = [(ไฟล์ wav พากย์, เวลาเริ่ม)] · ลำดับ: ดนตรีหลบเสียงพูด (sidechain) → รวม SFX/บรรยากาศ → บีบ → -14 LUFS / -1.5 dBTP"""
    save(D + 'k_music.wav', norm(music.b, 0.5)); save(D + 'k_fx.wav', norm(sfx.b + amb.b, 0.6))
    ins = ['-i', D + 'k_music.wav', '-i', D + 'k_fx.wav']; fl = []
    for i, (f, t) in enumerate(voices):
        ins += ['-i', f]; fl.append(f'[{i+2}:a]adelay={int(t*1000)}:all=1,'+VOICE_EQ+f',aformat=channel_layouts=stereo[v{i}]')
    nv = len(voices)
    fc = ';'.join(fl) + ';' + ''.join(f'[v{i}]' for i in range(nv)) + \
        f'amix=inputs={nv}:normalize=0,apad=whole_dur={dur}[vo];[vo]asplit=3[va][vb][vc];' \
        '[0:a]highpass=f=70,equalizer=f=250:t=q:w=1:g=-3[m0];[m0][va]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=400:makeup=1[mu];' \
        '[1:a]highpass=f=45[f0];[f0][vb]sidechaincompress=threshold=0.05:ratio=2:attack=10:release=200[fx];' \
        '[vc]volume=1.0[v];[mu]volume=0.33[m];[fx]volume=0.7[f];' \
        '[v][m][f]amix=inputs=3:normalize=0,acompressor=threshold=0.15:ratio=2.5:attack=8:release=150:makeup=1.6,' \
        'loudnorm=I=-14:TP=-1.5:LRA=4,aresample=48000[o]'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '[o]', '-t', str(dur), '-ar', '48000', out_wav], check=True)
