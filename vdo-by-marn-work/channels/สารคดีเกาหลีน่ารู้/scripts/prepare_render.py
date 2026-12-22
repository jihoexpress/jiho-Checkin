#!/usr/bin/env python3
"""เตรียมไฟล์ให้ Remotion: คัดลอกเสียง/ภาพไป remotion/public/ep/<ตอน>/ และเขียน props.json

ใช้:  python3 scripts/prepare_render.py episodes/<ตอน>
ผล:   remotion/public/ep/<ตอน>/{mix.wav, media/*}  +  episodes/<ตอน>/build/props.json
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def split_sub(text, max_len=26):
    """(ถ้าช็อตไม่มีคีย์ "sub" ที่แบ่งท่อนด้วย | เอง) แบ่งซับไทยตามช่องว่างเป็นท่อน ๆ ไม่เกิน ~max_len ตัวอักษร (บรรทัดละท่อน)"""
    words, out, cur = text.split(" "), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > max_len:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out


def main():
    ep_dir = sys.argv[1].rstrip("/")
    slug = os.path.basename(ep_dir)
    shots = json.load(open(os.path.join(ep_dir, "shots.json"), encoding="utf-8"))
    timing = json.load(open(os.path.join(ep_dir, "build", "timing.json"), encoding="utf-8"))
    credits = json.load(open(os.path.join(ep_dir, "media", "credits.json"), encoding="utf-8"))
    pub = os.path.join(ROOT, "remotion", "public", "ep", slug)
    os.makedirs(os.path.join(pub, "media"), exist_ok=True)
    shutil.copy(os.path.join(ep_dir, "build", "mix.wav"), os.path.join(pub, "mix.wav"))
    tmap = {t["id"]: t for t in timing["shots"]}
    out, missing = [], []
    for s in shots["shots"]:
        t = tmap[s["id"]]
        img = None
        if s.get("commons"):
            c = credits.get(s["commons"])
            if c and os.path.getsize(os.path.join(ep_dir, "media", c["file"])) > 0:
                img = f"ep/{slug}/media/{c['file']}"
                shutil.copy(os.path.join(ep_dir, "media", c["file"]), os.path.join(pub, "media", c["file"]))
            else:
                missing.append(s["commons"])
        if s.get("media"):  # ไฟล์ใน media/ ของตอน เช่น pixabay_123.mp4 หรือคลิป AI Video
            shutil.copy(os.path.join(ep_dir, "media", s["media"]), os.path.join(pub, "media", s["media"]))
            img = f"ep/{slug}/media/{s['media']}"
        if s.get("asset"):  # ไฟล์ของผู้ใช้ใน assets/ ของช่อง
            shutil.copy(os.path.join(ROOT, "assets", s["asset"]), os.path.join(pub, "media", s["asset"]))
            img = f"ep/{slug}/media/{s['asset']}"
        out.append(dict(id=s["id"], start=t["start"], end=t["end"], image=img, lines=s["sub"].split("|") if s.get("sub") else split_sub(s["text"]),
                        label=s.get("label"), big=s.get("big"), hook=s.get("hook"), card=s.get("card"),
                        tint=s.get("tint")))
    props = dict(title=shots["title"], channel="สารคดีเกาหลีน่ารู้", audio=f"ep/{slug}/mix.wav",
                 total=timing["total"], shots=out)
    json.dump(props, open(os.path.join(ep_dir, "build", "props.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if missing:
        print("⚠️ ยังไม่มีภาพ:", *missing, sep="\n  ")
    print("พร้อมเรนเดอร์:", os.path.join(ep_dir, "build", "props.json"))


if __name__ == "__main__":
    main()
