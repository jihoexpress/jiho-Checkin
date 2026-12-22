# ช่อง "สารคดีเกาหลีน่ารู้" — ระบบผลิตคลิป 10 ขั้น

ระบบนี้ทำตามขั้นตอน "ใช้ Google Antigravity สร้างวิดีโอ AI" ใช้ได้ทั้งใน **Antigravity** (กด Open Folder ที่โฟลเดอร์นี้)
และใน **Claude Code** กฎของช่องอยู่ใน `AGENTS.md` และ `.agent/rules/` ซึ่งเครื่องมือทั้งสองอ่านได้

## สถานะแต่ละขั้น
| ขั้น | ทำอะไร | สถานะ |
|---|---|---|
| 1 | ติดตั้ง Node.js, Python, FFmpeg | ✅ ในเครื่องคลาวด์ · บนคอมของผู้ใช้ ให้ติดตั้ง Antigravity เองแล้วสั่งในแชตว่า "ตรวจ Node.js Python FFmpeg ให้หน่อย" |
| 2 | 1 ช่อง = 1 โฟลเดอร์ | ✅ โฟลเดอร์นี้ แยกจากงานร้านทั้งหมด |
| 3 | API key ใน `.env` + เพดานงบ | ⏳ มี `.env.example` แล้ว · ผู้ใช้ต้องใส่คีย์และตั้ง Budget ใน Google Cloud เอง |
| 4 | กฎประจำช่อง | ✅ `AGENTS.md`, `.agent/rules/` |
| 5 | เปิดโฟลเดอร์และเลือกโมเดล | ใน Antigravity: Open Folder → เลือกโมเดลใน Dropdown |
| 6 | ค้นข้อมูลจริงก่อนเขียนบท | ✅ `scripts/research_facts.py` (ต้องใช้คีย์ Gemini) · ตอนนี้ Claude ค้นเว็บแทนได้ |
| 7 | บทพูด + เสียงพากย์ + เพลงคลอ | ✅ `scripts/make_audio.py` (Gemini TTS หรือ edge-tts สำรอง, เพลงสร้างเอง -26 dB, -14 LUFS) |
| 8 | ภาพ 3 ชั้น | ✅ ชั้น 1 `fetch_commons.py` · ⏳ ชั้น 2 `fetch_pixabay.py` และชั้น 3 `make_ai_video.py` เขียนแล้วแต่ยังไม่ได้ทดสอบเพราะยังไม่มีคีย์ |
| 9 | พรีวิวและเรนเดอร์ใน Remotion | ✅ `remotion/` |
| 10 | `_final.mp4` + metadata | ✅ `scripts/finalize.sh` + `publish_metadata.txt` (ผู้ใช้อัปโหลดเอง) |

## ติดตั้งครั้งแรก
```bash
cd remotion && npm install          # Remotion + ฟอนต์ Kanit/Noto Sans KR (ไม่ต้องใช้เน็ตตอนเรนเดอร์)
pip install edge-tts soundfile numpy # ตัวสำรองเสียงพากย์
cp .env.example .env                 # แล้วใส่คีย์เอง
```

## ทำหนึ่งตอน
```bash
E=episodes/ep02-<หัวข้อ>
python3 scripts/research_facts.py $E "<หัวข้อ>"     # 6 → research_facts.md (หรือให้ Claude ค้นเว็บเอง)
# เขียน $E/shots.json: แต่ละช็อตมี text (บทพูด), commons / media / asset (ภาพ), label, big, hook, sub, card
python3 scripts/fetch_commons.py --list $E           # 8 ชั้น 1 (บันทึกสัญญาอนุญาตลง media/credits.json)
python3 scripts/make_audio.py $E                     # 7 เสียง + เพลง + -14 LUFS → build/mix.wav, timing.json
python3 scripts/prepare_render.py $E                 # รวมเวลาเสียง + ภาพ → build/props.json
cd remotion && npx remotion studio                   # 9 พรีวิว (ใส่ props จาก build/props.json)
npx remotion still src/index.ts Short out.jpg --frame=300 --props=../$E/build/props.json   # เช็กสระไทยทีละเฟรม
npx remotion render src/index.ts Short ../$E/build/render.mp4 --props=../$E/build/props.json --codec=h264 --crf=20
cd .. && bash scripts/finalize.sh $E                 # 10 → $E/<ตอน>_final.mp4 (-14.0 LUFS)
```
`script_spoken.txt` ได้จาก text ของทุกช็อตใน shots.json (1 บรรทัดต่อ 1 ช็อต)

## ความเร็วจริงบนเครื่องคลาวด์ (CPU 4 คอร์)
- คลิป 67 วินาที: เสียง edge-tts ~1–2 นาที · เรนเดอร์ Remotion ~4–15 นาที (ขึ้นกับงานอื่นที่รันพร้อมกัน) · finalize ~1 นาที

## เรื่องคีย์ในเครื่องคลาวด์ของ Claude
- Gemini อ่านคีย์จาก header `x-goog-api-key` ฟอร์มใส่คีย์ในแชตบันทึก header นี้ไม่ได้
  ให้ไปที่ claude.ai → environment "jiho-Checkin voice (VoxCPM)" → Network secrets → host `generativelanguage.googleapis.com`, header `x-goog-api-key`
  แล้วตั้ง `GEMINI_VIA_PROXY=1` (สคริปต์จะไม่ใส่คีย์เอง proxy ใส่ให้)
- Pixabay รับคีย์ทาง URL ใช้ network secret ไม่ได้ ต้องใส่เป็นตัวแปร `PIXABAY_API_KEY` ของ environment (คนที่ใช้ environment เดียวกันอ่านค่าได้)
