#!/usr/bin/env python3
"""ขั้นที่ 8 ชั้นที่ 2: ฟุตเทจฟรีจาก Pixabay (ต้องมี PIXABAY_API_KEY ใน .env)

ใช้:  python3 scripts/fetch_pixabay.py episodes/<ตอน> "seoul street night" [--video] [--n 3]
ผล:   episodes/<ตอน>/media/pixabay_<id>.(jpg|mp4) + บันทึกลง media/credits.json
** ยังไม่ได้ทดสอบกับคีย์จริง ** — Pixabay รับคีย์ทาง URL (?key=) จึงต้องอยู่ใน .env ไม่ใช่ network secret
แล้วใส่ในช็อตด้วยคีย์ "asset_media": "pixabay_<id>.mp4"
"""
import argparse, json, os, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env():
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ep_dir"); ap.add_argument("query")
    ap.add_argument("--video", action="store_true"); ap.add_argument("--n", type=int, default=3)
    a = ap.parse_args(); load_env()
    key = os.environ.get("PIXABAY_API_KEY")
    if not key:
        raise SystemExit("ไม่มี PIXABAY_API_KEY ใน .env")
    base = "https://pixabay.com/api/videos/" if a.video else "https://pixabay.com/api/"
    q = dict(key=key, q=a.query, per_page=max(3, a.n), safesearch="true")
    if not a.video: q.update(orientation="vertical", image_type="photo")
    d = json.load(urllib.request.urlopen(base + "?" + urllib.parse.urlencode(q), timeout=60))
    mdir = os.path.join(a.ep_dir, "media"); os.makedirs(mdir, exist_ok=True)
    cp = os.path.join(mdir, "credits.json")
    credits = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    for h in d.get("hits", [])[:a.n]:
        if a.video:
            v = h["videos"].get("large") or h["videos"]["medium"]; url, ext = v["url"], "mp4"
        else:
            url, ext = h.get("largeImageURL") or h["webformatURL"], "jpg"
        name = f"pixabay_{h['id']}.{ext}"
        urllib.request.urlretrieve(url, os.path.join(mdir, name))
        credits[f"pixabay:{h['id']}"] = dict(file=name, title=h.get("tags", ""), license="Pixabay Content License",
                                             artist=h.get("user", ""), source=h["pageURL"], needs_attribution=False)
        print("ได้:", name, "|", h.get("tags"))
    json.dump(credits, open(cp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
