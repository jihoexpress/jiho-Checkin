#!/usr/bin/env python3
"""สร้างเสียงพากย์ด้วย VoxCPM2 (รองรับภาษาไทย) — ใช้ได้ทั้ง Voice Design และโคลนเสียง

ต้องรันด้วย venv ของ VoxCPM (ดู เสียงพากย์-VoxCPM.md):
    ~/voxcpm/.venv/bin/python vdo-by-marn-work/styles/voxcpm_tts.py ...

ตัวอย่าง
  # Voice Design: บรรยายลักษณะเสียงเป็นภาษาอังกฤษ/จีน แล้วใส่ข้อความ
  voxcpm_tts.py -t "คืนก่อนวันหยุด ลานหลังโรงเรือน..." \
      -d "A warm, calm Thai male narrator in his 30s, slow storytelling pace" -o nar.mp3

  # โคลนเสียงจากไฟล์ตัวอย่าง (wav/mp3 สั้น ๆ 3-15 วินาที)
  voxcpm_tts.py -t "ผมอยากสร้างบ้านให้แม่" -r ref.wav -o yod.mp3
  # โคลนแบบแม่นขึ้น (ต้องรู้ข้อความที่พูดในไฟล์อ้างอิง)
  voxcpm_tts.py -t "..." -r ref.wav --ref-text "ข้อความในไฟล์อ้างอิง" -o out.mp3

  # หลายบรรทัดในรอบเดียว (โหลดโมเดลครั้งเดียว): ไฟล์ JSON รายการ
  #   [{"text": "...", "out": "a.mp3", "desc": "..."}, {"text": "...", "out": "b.mp3", "ref": "x.wav"}]
  voxcpm_tts.py --batch lines.json

ผลลัพธ์: .wav (48 kHz) หรือ .mp3 (ต้องมี ffmpeg) ตามนามสกุลไฟล์ปลายทาง
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time

DEFAULT_MODEL = os.environ.get("VOXCPM_MODEL", os.path.expanduser("~/voxcpm/models/VoxCPM2"))


def load_model(model_path, threads=None):
    import torch
    if threads:
        torch.set_num_threads(threads)
    from voxcpm import VoxCPM
    # load_denoiser=False: ตัวลดเสียงรบกวน (ZipEnhancer) ดาวน์โหลดจาก modelscope ซึ่งไม่จำเป็น
    # optimize=False: torch.compile บน CPU ช้าในการเริ่มและไม่ได้ช่วยมาก
    return VoxCPM.from_pretrained(model_path, load_denoiser=False, optimize=False)


def save_audio(wav, sr, out_path, bitrate="64k"):
    import soundfile as sf
    out_path = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    if out_path.lower().endswith(".wav"):
        sf.write(out_path, wav, sr)
        return out_path
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp_path = tmp.name
    try:
        sf.write(tmp_path, wav, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_path,
                        "-ac", "1", "-b:a", bitrate, out_path], check=True)
    finally:
        os.unlink(tmp_path)
    return out_path


def synth(model, text, out, desc=None, ref=None, ref_text=None, cfg=2.0, steps=10, seed=None, norm=True):
    import numpy as np
    if seed is not None:
        import torch, random
        torch.manual_seed(seed); random.seed(seed); np.random.seed(seed)
    target = f"({desc}){text}" if desc else text
    kw = dict(text=target, cfg_value=cfg, inference_timesteps=steps)
    if ref:
        ref = _to_wav(ref)
        kw["reference_wav_path"] = ref
        if ref_text:  # โหมดต่อเนื่อง (ultimate cloning) — เลียนสำเนียงได้ใกล้กว่า
            kw["prompt_wav_path"] = ref
            kw["prompt_text"] = ref_text
    t0 = time.time()
    wav = model.generate(**kw)
    secs = time.time() - t0
    sr = model.tts_model.sample_rate
    if norm and len(wav) and np.max(np.abs(wav)) > 0:
        # ความดังที่ออกมาไม่คงที่ (โดยเฉพาะ Voice Design ค่อนข้างเบา) — ปรับ peak ไว้ที่ -1 dBFS
        wav = wav * (0.89 / float(np.max(np.abs(wav))))
    path = save_audio(wav, sr, out)
    dur = len(wav) / sr
    peak = float(np.max(np.abs(wav))) if len(wav) else 0.0
    rms = float(np.sqrt(np.mean(np.square(wav)))) if len(wav) else 0.0
    info = dict(out=path, audio_sec=round(dur, 2), gen_sec=round(secs, 1),
                rtf=round(secs / dur, 2) if dur else None, peak=round(peak, 3),
                rms_db=round(20 * np.log10(rms + 1e-9), 1))
    print(json.dumps(info, ensure_ascii=False), flush=True)
    return info


_converted = {}


def _to_wav(path):
    """แปลงไฟล์อ้างอิงที่ไม่ใช่ wav (เช่น mp3 จาก edge-tts) เป็น wav 16 kHz mono"""
    if path.lower().endswith(".wav"):
        return path
    if path not in _converted:
        fd, tmp = tempfile.mkstemp(suffix=".wav"); os.close(fd)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000", tmp], check=True)
        _converted[path] = tmp
    return _converted[path]


def main():
    ap = argparse.ArgumentParser(description="VoxCPM2 Thai TTS")
    ap.add_argument("-t", "--text", help="ข้อความที่จะพูด")
    ap.add_argument("-o", "--out", help="ไฟล์ปลายทาง .mp3 หรือ .wav")
    ap.add_argument("-d", "--desc", help="คำบรรยายเสียง (Voice Design) จะใส่ในวงเล็บนำหน้าข้อความ")
    ap.add_argument("-r", "--ref", help="ไฟล์เสียงอ้างอิงสำหรับโคลนเสียง")
    ap.add_argument("--ref-text", help="ข้อความที่พูดในไฟล์อ้างอิง (ทำให้โคลนแม่นขึ้น)")
    ap.add_argument("--batch", help="ไฟล์ JSON รายการหลายบรรทัด")
    ap.add_argument("--cfg", type=float, default=2.0, help="guidance (ค่าเริ่ม 2.0)")
    ap.add_argument("--steps", type=int, default=10, help="จำนวนรอบ diffusion (น้อย=เร็วขึ้น คุณภาพลดลง)")
    ap.add_argument("--seed", type=int, help="ล็อกผลให้ซ้ำได้")
    ap.add_argument("--no-norm", action="store_true", help="ไม่ปรับความดัง (ค่าเริ่ม: ปรับ peak เป็น -1 dBFS)")
    ap.add_argument("--threads", type=int, help="จำนวนเธรด CPU")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    a = ap.parse_args()

    if a.batch:
        with open(a.batch, encoding="utf-8") as f:
            jobs = json.load(f)
    elif a.text and a.out:
        jobs = [dict(text=a.text, out=a.out, desc=a.desc, ref=a.ref, ref_text=a.ref_text)]
    else:
        ap.error("ต้องระบุ --text และ --out หรือ --batch")

    t0 = time.time()
    model = load_model(a.model, a.threads)
    print(json.dumps({"load_sec": round(time.time() - t0, 1)}), file=sys.stderr, flush=True)
    for j in jobs:
        synth(model, j["text"], j["out"], j.get("desc"), j.get("ref"), j.get("ref_text"),
              j.get("cfg", a.cfg), j.get("steps", a.steps), j.get("seed", a.seed), not a.no_norm)


if __name__ == "__main__":
    main()
