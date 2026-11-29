#!/bin/sh
# Yeni bir oturumda bir kez çalıştır: python bağımlılıkları + whisper modeli (+ yüz algılama için OpenCV)
PKGS="faster-whisper numpy pillow scipy requests opencv-python-headless"
pip install -q $PKGS 2>/dev/null || pip install -q --break-system-packages $PKGS
python3 -c "from faster_whisper import WhisperModel; WhisperModel('medium', device='cpu', compute_type='int8')"
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg fonts-dejavu-core)
# OpenCV kurulamazsa sorun değil: akıllı kırpma detay yoğunluğuna göre odak bulur (tools/imgmeta.py)
