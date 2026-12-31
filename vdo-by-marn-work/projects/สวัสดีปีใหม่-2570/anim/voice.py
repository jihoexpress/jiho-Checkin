# เสียงพากย์คลิปสวัสดีปีใหม่ — ผู้บรรยายชายหนุ่มของร้าน (Niwat -5% +4Hz ตาม styles/แบบเสียง-ผู้บรรยายชายหนุ่ม.md)
# + ป้าซุนจาพูดเกาหลี (ko-KR-SunHiNeural) · รัน: /root/voxcpm/.venv/bin/python anim/voice.py build/
import asyncio, json, os, ssl, subprocess, sys, time
import edge_tts, edge_tts.network as n, edge_tts.communicate as c
ctx = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt'); n.SSL_CTX = ctx; c.SSL_CTX = ctx
D = sys.argv[1]; os.makedirs(D, exist_ok=True)
LINES = [  # (id, เสียง, rate, pitch, ข้อความ)
    ('l1', 'th-TH-NiwatNeural', '-5%', '+4Hz', 'สวัสดีปีใหม่ 2570 ครับ'),
    ('l2', 'ko-KR-SunHiNeural', '-8%', '+0Hz', '새해 복 많이 받으세요!'),
    ('l3', 'th-TH-NiwatNeural', '-5%', '+4Hz', 'ขอบคุณทุกครอบครัว ที่ไว้ใจให้เราส่งความคิดถึง ข้ามระหว่างไทยกับเกาหลี ตลอดปีที่ผ่านมา'),
    ('l4', 'th-TH-NiwatNeural', '-5%', '+4Hz', 'ขอให้ปีใหม่นี้ ทุกคนสุขภาพแข็งแรง และได้อยู่ใกล้คนที่รักนะครับ'),
    ('l5', 'th-TH-NiwatNeural', '-5%', '+4Hz', 'จากใจ บ้านส่งของเกาหลีครับ'),
]
out = {}
for lid, v, r, p, t in LINES:
    mp3 = f'{D}{lid}.mp3'; wav = f'{D}{lid}.wav'
    if not (os.path.exists(mp3) and os.path.getsize(mp3) > 2000):
        for a in range(8):
            try:
                asyncio.run(edge_tts.Communicate(t, v, rate=r, pitch=p).save(mp3 + '.part'))
                if os.path.getsize(mp3 + '.part') > 2000: os.replace(mp3 + '.part', mp3); break
            except Exception as e: print('retry', lid, type(e).__name__, flush=True)
            time.sleep(4)
        else: raise SystemExit('fail ' + lid)
    eq = 'highpass=f=90,equalizer=f=200:t=q:w=1:g=-2' if 'Niwat' in v else 'highpass=f=110'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,' + eq,
                    '-ar', '48000', '-ac', '1', wav], check=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
    out[lid] = dict(dur=round(dur, 3), text=t); print(lid, round(dur, 2), t, flush=True)
json.dump(out, open(D + 'voice.json', 'w'), ensure_ascii=False, indent=1)
