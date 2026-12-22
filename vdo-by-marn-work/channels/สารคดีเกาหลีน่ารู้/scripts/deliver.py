#!/usr/bin/env python3
"""ส่งงาน: คัดลอกผลงานไป vdo-by-marn-work/projects/สารคดีเกาหลีน่ารู้/<ตอน>/ ตามกฎบันทึกลง Google Drive
(sync-to-drive.bat จะคัดลอกจากที่นั่นลง J:\\ไดรฟ์ของฉัน\\งานคลิป Ai\\สารคดีเกาหลีน่ารู้\\<ตอน>\\)

ใช้:  python3 scripts/deliver.py episodes/<ตอน>
ผล:   <ตอน>.mp4 · <ตอน>-บทพากย์.md · <ตอน>.srt · <ตอน>-โพสต์.md
"""
import json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNEL = os.path.basename(ROOT)


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    ep = sys.argv[1].rstrip("/"); name = os.path.basename(ep)
    dst = os.path.join(ROOT, "..", "..", "projects", CHANNEL, name); os.makedirs(dst, exist_ok=True)
    props = json.load(open(os.path.join(ep, "build", "props.json"), encoding="utf-8"))
    shots = json.load(open(os.path.join(ep, "shots.json"), encoding="utf-8"))
    shutil.copy(os.path.join(ep, f"{name}_final.mp4"), os.path.join(dst, f"{name}.mp4"))
    # ซับ .srt: แบ่งเวลาแต่ละช็อตตามความยาวท่อน (2 ท่อนต่อหน้า เหมือนในคลิป)
    n, out = 1, []
    for s in props["shots"]:
        pages = [s["lines"][i:i + 2] for i in range(0, len(s["lines"]), 2)]
        total = sum(len(l) for l in s["lines"]); t = s["start"]
        for p in pages:
            d = (s["end"] - s["start"]) * sum(len(l) for l in p) / total
            out.append(f"{n}\n{ts(t)} --> {ts(t + d)}\n" + "\n".join(p) + "\n"); n += 1; t += d
    open(os.path.join(dst, f"{name}.srt"), "w", encoding="utf-8").write("\n".join(out))
    with open(os.path.join(dst, f"{name}-บทพากย์.md"), "w", encoding="utf-8") as f:
        f.write(f"# {shots['title']}\nช่อง: {CHANNEL} · {props['total']:.0f} วินาที · 9:16\n\n")
        for s in props["shots"]:
            f.write(f"- [{ts(s['start'])[3:8]}] {next(x['text'] for x in shots['shots'] if x['id'] == s['id'])}\n")
        f.write(f"\nข้อมูลจริงและแหล่งอ้างอิง: channels/{CHANNEL}/{ep}/research_facts.md\n")
    meta = open(os.path.join(ep, "publish_metadata.txt"), encoding="utf-8").read()
    open(os.path.join(dst, f"{name}-โพสต์.md"), "w", encoding="utf-8").write(f"# ข้อความโพสต์ {name}\n\n```\n{meta}```\n")
    print("ส่งงานไว้ที่", os.path.normpath(dst)); [print(" ", x) for x in sorted(os.listdir(dst))]


if __name__ == "__main__":
    main()
