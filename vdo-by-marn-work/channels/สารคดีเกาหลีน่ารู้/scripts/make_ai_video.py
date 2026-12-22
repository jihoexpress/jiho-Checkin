#!/usr/bin/env python3
"""ขั้นที่ 8 ชั้นที่ 3: สร้างคลิป AI Video ด้วย Veo ผ่าน Gemini API — ใช้เฉพาะฉากที่ไม่มีภาพจริง

ใช้:  python3 scripts/make_ai_video.py episodes/<ตอน> <ชื่อไฟล์> "prompt ภาษาอังกฤษ"
ผล:   episodes/<ตอน>/media/<ชื่อไฟล์>.mp4  (และนับโควตาใน media/ai_video_log.json)
- โควตา: ไม่เกิน MAX_AI_VIDEO_CLIPS_PER_EPISODE (ค่าเริ่ม 5) ต่อตอน — เกินแล้วสคริปต์จะไม่ยอมสร้าง
- Veo คิดเงินตามวินาที ตั้งเพดานงบใน Google Cloud Billing ก่อนใช้
** ยังไม่ได้ทดสอบกับคีย์จริง ** ชื่อโมเดลเปลี่ยนบ่อย ตั้งได้ที่ VEO_MODEL ใน .env
"""
import json, os, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://generativelanguage.googleapis.com/v1beta"


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)


def call(url, body=None):
    h = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"): h["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, h)
    return urllib.request.urlopen(req, timeout=120)


def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    ep_dir, name, prompt = sys.argv[1:4]
    load_env()
    mdir = os.path.join(ep_dir, "media"); os.makedirs(mdir, exist_ok=True)
    logp = os.path.join(mdir, "ai_video_log.json")
    log = json.load(open(logp, encoding="utf-8")) if os.path.exists(logp) else []
    limit = int(os.environ.get("MAX_AI_VIDEO_CLIPS_PER_EPISODE", 5))
    if len(log) >= limit:
        sys.exit(f"ครบโควตา AI Video {limit} คลิปของตอนนี้แล้ว")
    model = os.environ.get("VEO_MODEL", "veo-3.0-fast-generate-001")
    body = {"instances": [{"prompt": prompt + " Vertical 9:16, documentary style, no text, no logos."}],
            "parameters": {"aspectRatio": "9:16"}}
    op = json.load(call(f"{API}/models/{model}:predictLongRunning", body))
    while not op.get("done"):
        time.sleep(10)
        op = json.load(call(f"{API}/{op['name']}"))
    uri = op["response"]["generateVideoResponse"]["generatedSamples"][0]["video"]["uri"]
    out = os.path.join(mdir, name + ".mp4")
    with call(uri) as r, open(out, "wb") as f:
        f.write(r.read())
    log.append(dict(file=name + ".mp4", model=model, prompt=prompt, time=time.strftime("%Y-%m-%d %H:%M")))
    json.dump(log, open(logp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ได้:", out, f"(ใช้โควตา {len(log)}/{limit})")


if __name__ == "__main__":
    main()
