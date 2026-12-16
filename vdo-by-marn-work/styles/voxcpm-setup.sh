#!/bin/bash
# ติดตั้ง VoxCPM2 (เสียงพากย์ไทย) ไว้นอก repository: ~/voxcpm  (venv ~6.5 GB + โมเดล 4.7 GB)
# รันซ้ำได้ ข้ามขั้นที่ทำแล้ว — ใช้เป็น setup script ของ cloud environment ได้
D=${VOXCPM_DIR:-/root/voxcpm}
UV=$(command -v uv || echo /root/.local/bin/uv)
mkdir -p "$D"
if [ ! -x "$D/.venv/bin/python" ] || ! "$D/.venv/bin/python" -c "import voxcpm" 2>/dev/null; then
  "$UV" venv -q --allow-existing -p 3.12 "$D/.venv"
  "$UV" pip install -q --python "$D/.venv/bin/python" voxcpm edge-tts soundfile faster-whisper librosa
fi
if [ ! -f "$D/models/VoxCPM2/model.safetensors" ]; then
  "$D/.venv/bin/python" -c "from huggingface_hub import snapshot_download as s; s('openbmb/VoxCPM2', local_dir='$D/models/VoxCPM2')" \
    || echo "voxcpm-setup: model download failed (run this script again later)"
fi
exit 0
