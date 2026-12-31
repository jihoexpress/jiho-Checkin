#!/usr/bin/env python3
"""ดึงภาพจาก Wikimedia Commons พร้อมบันทึกสัญญาอนุญาต (ขั้นที่ 8 ชั้นที่ 1: ภาพจริง/Public Domain)

ใช้:  python3 scripts/fetch_commons.py episodes/<ตอน> "File:ชื่อไฟล์.jpg" ["File:..."] ...
     หรือ  --list episodes/<ตอน>/shots.json  (อ่านคีย์ "commons" ของทุกช็อต)
ผล:   episodes/<ตอน>/media/<ชื่อ>.jpg  +  media/credits.json (ผู้สร้าง สัญญาอนุญาต ลิงก์ต้นฉบับ)
รับเฉพาะ Public Domain / CC0 / CC BY / CC BY-SA เท่านั้น ภาพอื่นจะถูกข้ามและแจ้งเตือน
"""
import json, os, re, sys, time, urllib.parse, urllib.request

UA = "KoreaDocVideoTool/0.1 (educational video research)"
API = "https://commons.wikimedia.org/w/api.php"
OK_LICENSE = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?[- ]?\d)", re.I)


def get(url, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and i < tries - 1:
                time.sleep(5 * (i + 1)); continue
            raise


def strip_html(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def info_batch(titles, width=1280):
    """ขอข้อมูลภาพทีละไม่เกิน 40 ไฟล์ในคำขอเดียว (Commons จำกัดจำนวนคำขอต่อนาที)"""
    pages = {}
    for i in range(0, len(titles), 40):
        q = dict(action="query", titles="|".join(titles[i:i + 40]), prop="imageinfo",
                 iiprop="url|extmetadata|size", iiurlwidth=width, format="json")
        d = json.loads(get(API + "?" + urllib.parse.urlencode(q)))["query"]
        alias = {n["to"]: n["from"] for n in d.get("normalized", [])}
        for pg in d["pages"].values():
            pages[alias.get(pg["title"], pg["title"])] = pg
        time.sleep(2)
    return pages


def fetch(ep_dir, title, page):
    if "imageinfo" not in page:
        print("ไม่พบ:", title); return None
    ii = page["imageinfo"][0]; md = ii.get("extmetadata", {})
    lic = strip_html(md.get("LicenseShortName", {}).get("value", ""))
    if not OK_LICENSE.match(lic):
        print(f"ข้าม (สัญญาอนุญาต '{lic}'):", title); return None
    # Commons จำกัดอัตราการโหลดไฟล์ต้นฉบับ จึงใช้ภาพย่อขนาดมาตรฐาน (thumb.wikimedia.org)
    url = ii.get("thumburl") or ii["url"]
    name = re.sub(r"[^\w.-]+", "_", title.split(":", 1)[1])
    name = os.path.splitext(name)[0] + os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
    out = os.path.join(ep_dir, "media", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        data = get(url)  # โหลดครบก่อนค่อยเขียน ไม่ให้เหลือไฟล์ว่างเมื่อโหลดพัง
        with open(out, "wb") as f:
            f.write(data)
        time.sleep(1.5)
    info = dict(file=name, title=title, license=lic,
                artist=strip_html(md.get("Artist", {}).get("value", ""))[:200],
                source="https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                needs_attribution=not re.match(r"^(public domain|pd|cc0)", lic, re.I))
    print("ได้:", name, "|", lic)
    return info


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--list":
        ep_dir = args[1]
        shots = json.load(open(os.path.join(ep_dir, "shots.json"), encoding="utf-8"))
        titles = sorted({s["commons"] for s in shots["shots"] if s.get("commons")})
    else:
        ep_dir, titles = args[0], args[1:]
    cred_path = os.path.join(ep_dir, "media", "credits.json")
    credits = json.load(open(cred_path, encoding="utf-8")) if os.path.exists(cred_path) else {}
    todo = [t for t in titles if not (t in credits and os.path.exists(os.path.join(ep_dir, "media", credits[t]["file"]))
                                      and os.path.getsize(os.path.join(ep_dir, "media", credits[t]["file"])) > 0)]
    pages = info_batch(todo) if todo else {}
    for t in titles:
        if t in credits and os.path.exists(os.path.join(ep_dir, "media", credits[t]["file"])) \
                and os.path.getsize(os.path.join(ep_dir, "media", credits[t]["file"])) > 0:
            continue
        try:
            info = fetch(ep_dir, t, pages.get(t, {}))
        except Exception as e:  # ไฟล์เดียวพังไม่ให้ทั้งชุดหยุด
            print("ผิดพลาด:", t, "|", e); info = None
        if info:
            credits[t] = info
        time.sleep(1)
    os.makedirs(os.path.dirname(cred_path), exist_ok=True)
    json.dump(credits, open(cred_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
