#!/usr/bin/env python3
"""ขั้นที่ 7: เสียงพากย์ทีละช็อต + เพลงคลอ (สร้างเอง ไม่ติดลิขสิทธิ์) + มิกซ์ -14 LUFS

ใช้:  /root/voxcpm/.venv/bin/python scripts/make_audio.py episodes/<ตอน> [--engine gemini|edge]
ผล:   episodes/<ตอน>/build/voice/*.wav, timing.json, music.wav, mix.wav
- engine ค่าเริ่ม: gemini ถ้ามีคีย์ ไม่งั้น edge (edge-tts th-TH-PremwadeeNeural)
- เพลงคลอ -26 dB (RMS) ใต้เสียงพากย์ที่ระดับ ~-16 dB, แล้ว loudnorm ทั้งก้อนเป็น -14 LUFS / TP -1.5
"""
import argparse, asyncio, base64, json, os, ssl, subprocess, sys, time, urllib.request
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
CA = "/root/.ccr/ca-bundle.crt"


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def ffmpeg(*a):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)


def read_mono(path):
    tmp = path + ".48k.wav"
    ffmpeg("-i", path, "-ac", "1", "-ar", str(SR), tmp)
    x, _ = sf.read(tmp, dtype="float32"); os.unlink(tmp)
    return x


# ---------- TTS ----------
def tts_edge(text, out_mp3):
    import edge_tts, edge_tts.network as n, edge_tts.communicate as c
    if os.path.exists(CA):  # proxy ของ cloud ใช้ CA ของตัวเอง
        ctx = ssl.create_default_context(cafile=CA); n.SSL_CTX = ctx; c.SSL_CTX = ctx
    voice = os.environ.get("EDGE_FALLBACK_VOICE", "th-TH-PremwadeeNeural")
    for i in range(5):  # บริการตัดการเชื่อมต่อเป็นครั้งคราว
        try:
            tmp = out_mp3 + ".part"  # เขียนไฟล์ชั่วคราวก่อน ไม่ให้เหลือไฟล์เสียครึ่ง ๆ
            asyncio.run(edge_tts.Communicate(text, voice, rate="+0%", pitch="+0Hz").save(tmp))
            if os.path.getsize(tmp) > 2000:
                os.replace(tmp, out_mp3); return
        except Exception as e:
            print("  edge-tts ลองใหม่:", type(e).__name__); time.sleep(4)
    raise RuntimeError("edge-tts ไม่สำเร็จ")


def tts_gemini(text, out_wav):
    model = os.environ.get("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts")
    voice = os.environ.get("NARRATOR_VOICE", "Kore")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    prompt = "อ่านเป็นผู้บรรยายสารคดีหญิง น้ำเสียงสงบ อบอุ่น ชัดเจน จังหวะปานกลาง: " + text
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    headers = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        headers["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(url, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    x = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768  # 24 kHz mono
    sf.write(out_wav, x, 24000)


def trim(x, thr=0.01, pad=0.04):
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx): return x
    a = max(0, idx[0] - int(pad * SR)); b = min(len(x), idx[-1] + int(pad * SR))
    return x[a:b]


# ---------- เพลงคลอ ----------
def music_bed(dur, seed=3):
    """แพดนุ่ม + โน้ตดีดเพนทาโทนิก (กลิ่นเครื่องสายเกาหลี) คีย์ D ช้า ๆ"""
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[50, 57, 62, 66], [47, 54, 59, 62], [43, 50, 55, 59], [45, 52, 57, 61]]  # D Bm G A
    bar = 4.8
    out = np.zeros_like(t)
    for i in range(int(dur / bar) + 1):
        t0 = i * bar; seg = (t >= t0) & (t < t0 + bar + 1.2)
        tt = t[seg] - t0
        e = np.minimum(1, tt / 1.2) * np.clip((bar + 1.2 - tt) / 1.2, 0, 1)
        for m in chords[i % 4]:
            f = hz(m)
            out[seg] += e * 0.12 * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.003 * f * tt))
    scale = [62, 64, 66, 69, 71, 74, 76]  # D เพนทาโทนิก
    tk = 0.0
    while tk < dur - 1:
        if rng.random() < 0.7:
            m = scale[rng.integers(len(scale))]; f = hz(m)
            n = int(1.6 * SR); i0 = int(tk * SR); i1 = min(len(t), i0 + n)
            tt = np.arange(i1 - i0) / SR
            out[i0:i1] += 0.18 * np.exp(-tt * 3.2) * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 6))
        tk += 0.6 * rng.integers(1, 4)
    out *= np.minimum(1, t / 2) * np.clip((dur - t) / 2.5, 0, 1)  # เฟดเข้าออก
    return out


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep_dir"); ap.add_argument("--engine", choices=["gemini", "edge"])
    ap.add_argument("--gap", type=float, default=0.35, help="ช่วงเงียบระหว่างช็อต (วินาที)")
    ap.add_argument("--lead", type=float, default=0.4, help="เงียบก่อนประโยคแรก")
    ap.add_argument("--tail", type=float, default=1.6, help="เพลงต่อท้ายหลังประโยคสุดท้าย")
    a = ap.parse_args()
    load_env()
    engine = a.engine or ("gemini" if os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_VIA_PROXY") else "edge")
    shots = json.load(open(os.path.join(a.ep_dir, "shots.json"), encoding="utf-8"))["shots"]
    b = os.path.join(a.ep_dir, "build"); vdir = os.path.join(b, "voice"); os.makedirs(vdir, exist_ok=True)

    clips, timing, t = [], [], a.lead
    for s in shots:
        raw = os.path.join(vdir, f"{s['id']:02d}.{engine}." + ("mp3" if engine == "edge" else "wav"))
        if not os.path.exists(raw):
            print(f"เสียงช็อต {s['id']} ({engine})")
            (tts_edge if engine == "edge" else tts_gemini)(s["text"], raw)
        x = trim(read_mono(raw))
        x = x * (10 ** ((-16 - rms_db(x)) / 20))  # ทุกประโยคดังเท่ากัน ~-16 dB RMS
        clips.append((t, x))
        d = len(x) / SR
        timing.append(dict(id=s["id"], start=round(t, 3), end=round(t + d, 3)))
        t += d + a.gap
    total = t - a.gap + a.tail

    voice = np.zeros(int(total * SR) + 1, dtype=np.float32)
    for t0, x in clips:
        i0 = int(t0 * SR); voice[i0:i0 + len(x)] += x
    music = music_bed(total)[:len(voice)]
    music = np.pad(music, (0, len(voice) - len(music)))
    music *= 10 ** ((-26 - rms_db(music)) / 20)  # เพลงคลอ -26 dB
    sf.write(os.path.join(b, "voice.wav"), voice, SR)
    sf.write(os.path.join(b, "music.wav"), music.astype(np.float32), SR)
    mix = voice + music
    pre = os.path.join(b, "mix_pre.wav"); sf.write(pre, mix.astype(np.float32), SR)
    ffmpeg("-i", pre, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", str(SR), "-ac", "2", os.path.join(b, "mix.wav"))
    os.unlink(pre)
    json.dump(dict(engine=engine, total=round(total, 3), shots=timing),
              open(os.path.join(b, "timing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"รวม {total:.1f} วินาที · เสียง {engine} · บันทึก {b}/mix.wav")


if __name__ == "__main__":
    main()
