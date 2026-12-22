#!/bin/bash
# ขั้นที่ 10: ทำไฟล์ _final.mp4 — ปรับเสียงเป็น -14.0 LUFS / TP -1.5 (2 รอบ) แล้วรายงานค่าจริง
# ใช้: bash scripts/finalize.sh episodes/<ตอน>
set -e
EP=${1%/}; NAME=$(basename "$EP"); IN="$EP/build/render.mp4"; OUT="$EP/${NAME}_final.mp4"
J=$(ffmpeg -hide_banner -i "$IN" -af loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i "$IN" -c:v libx264 -crf 22 -preset medium -pix_fmt yuv420p -movflags +faststart \
  -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
  -c:a aac -b:a 192k -ar 48000 "$OUT"
echo "ไฟล์: $OUT ($(du -h "$OUT" | cut -f1))"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration -of compact "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E " I:| Peak:"
