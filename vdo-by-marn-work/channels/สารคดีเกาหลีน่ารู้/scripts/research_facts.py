#!/usr/bin/env python3
"""ขั้นที่ 6: ค้นข้อมูลจริงด้วย Gemini + Google Search Grounding แล้วตรวจซ้ำรอบที่ 2

ใช้:  python3 scripts/research_facts.py episodes/<ตอน> "หัวข้อ เช่น ประวัติการสร้างอักษรฮันกึล"
ผล:   episodes/<ตอน>/research_facts.md (ข้อเท็จจริง + ลิงก์แหล่งข้อมูล + ผลตรวจรอบ 2)

ต้องมี GEMINI_API_KEY ใน .env (หรือบันทึกเป็น network secret ของ environment ที่ส่ง header x-goog-api-key ให้)
ถ้าไม่มีคีย์ สคริปต์จะหยุดและบอกให้ค้นเว็บเองแล้วกรอกไฟล์ตามแม่แบบเดียวกัน
"""
import json, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def gemini(prompt, grounded=True):
    model = os.environ.get("GEMINI_TEXT_MODEL", "gemini-2.5-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    if grounded:
        body["tools"] = [{"google_search": {}}]
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("GEMINI_API_KEY")
    if key:
        headers["x-goog-api-key"] = key
    req = urllib.request.Request(url, json.dumps(body).encode(), headers)
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    cand = d["candidates"][0]
    text = "".join(p.get("text", "") for p in cand["content"]["parts"])
    sources = []
    for ch in cand.get("groundingMetadata", {}).get("groundingChunks", []):
        w = ch.get("web", {})
        if w.get("uri"):
            sources.append((w.get("title", ""), w["uri"]))
    return text, sources


ROUND1 = """ค้นข้อมูลจากเว็บเรื่อง: {topic}
สำหรับคลิปสารคดีสั้นภาษาไทย 60-90 วินาที ให้สรุปเป็นข้อเท็จจริงสั้น ๆ 10-15 ข้อ เรียงตามเวลา
แต่ละข้อมีปี ค.ศ. ชื่อคน/สถานที่ที่ถูกต้อง และบอกว่าแหล่งข้อมูลตรงกันหรือขัดกัน
ห้ามเดา ถ้าไม่แน่ใจให้เขียนว่า "ไม่แน่ใจ" ตอบเป็นภาษาไทย"""

ROUND2 = """ตรวจสอบข้อเท็จจริงต่อไปนี้ทีละข้อด้วยการค้นเว็บใหม่ (อย่าเชื่อข้อความเดิม)
ให้ตอบทุกข้อเป็นรูปแบบ:  ข้อ N: ยืนยัน / แก้ไข (ระบุค่าที่ถูก) / ตัดออก (ยืนยันไม่ได้) — เหตุผลสั้น ๆ
ข้อเท็จจริง:
{facts}"""


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    ep_dir, topic = sys.argv[1], sys.argv[2]
    load_env()
    if not os.environ.get("GEMINI_API_KEY") and not os.environ.get("GEMINI_VIA_PROXY"):
        sys.exit("ไม่มี GEMINI_API_KEY — ให้ค้นเว็บเองแล้วกรอก research_facts.md ตามแม่แบบใน README.md "
                 "(ถ้าบันทึกคีย์เป็น network secret แล้ว ให้ตั้ง GEMINI_VIA_PROXY=1)")
    facts, src1 = gemini(ROUND1.format(topic=topic))
    check, src2 = gemini(ROUND2.format(facts=facts))
    out = os.path.join(ep_dir, "research_facts.md")
    os.makedirs(ep_dir, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# ข้อมูลจริง: {topic}\n\n> สร้างด้วย Gemini + Google Search Grounding (ตรวจ 2 รอบ) — ต้องอ่านรอบสุดท้ายก่อนเขียนบท\n\n")
        f.write("## รอบ 1: ข้อเท็จจริง\n\n" + facts.strip() + "\n\n### แหล่งข้อมูลรอบ 1\n")
        f.writelines(f"- [{t or u}]({u})\n" for t, u in src1)
        f.write("\n## รอบ 2: ผลตรวจซ้ำ\n\n" + check.strip() + "\n\n### แหล่งข้อมูลรอบ 2\n")
        f.writelines(f"- [{t or u}]({u})\n" for t, u in src2)
        f.write("\n## ข้อที่ใช้ในบทได้\n(ให้คัดเฉพาะข้อที่รอบ 2 \"ยืนยัน\" มาไว้ตรงนี้)\n")
    print("บันทึก", out)


if __name__ == "__main__":
    main()
