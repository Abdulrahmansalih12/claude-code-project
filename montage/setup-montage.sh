#!/bin/bash
# Montage tools. A failed step prints a warning and never blocks the session.
export DEBIAN_FRONTEND=noninteractive PATH="/root/.local/bin:/opt/node22/bin:$PATH"
warn() { echo "WARN: $1 failed"; }
GH=https://github.com

system_tools() {
  apt-get update -qq
  apt-get install -y -qq --no-install-recommends ffmpeg sox libsox-fmt-all melt mkvtoolnix \
    mediainfo gifsicle libimage-exiftool-perl inkscape blender rubberband-cli imagemagick \
    fonts-noto-core fonts-noto-color-emoji fonts-hosny-amiri fonts-kacst \
    fonts-sil-scheherazade >/tmp/montage-apt.log 2>&1
}
python_tools() {
  uv venv -q --clear --python 3.12 /opt/montage &&
  VIRTUAL_ENV=/opt/montage uv pip install -q moviepy faster-whisper opencv-python-headless \
    scenedetect librosa pydub soundfile noisereduce yt-dlp auto-editor pysubs2 \
    arabic-reshaper python-bidi "rembg[cpu,cli]" scipy scikit-image fast-simplification \
    shapely playwright onnxruntime sherpa-onnx || return 1
  for b in yt-dlp auto-editor scenedetect rembg; do
    ln -sf /opt/montage/bin/$b /usr/local/bin/$b
  done
  printf '#!/bin/sh\nexec /opt/montage/bin/python "$@"\n' > /usr/local/bin/montage-python
  chmod +x /usr/local/bin/montage-python
}
speech_model() {
  mkdir -p /opt/montage-models
  curl -fsSL $GH/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 |
    tar xj -C /opt/montage-models --exclude='*-encoder.onnx' --exclude='*-decoder.onnx'
}
cutout_model() {
  mkdir -p /root/.u2net
  curl -fsSL -o /root/.u2net/u2net.onnx $GH/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx
}
arabic_font() {
  mkdir -p /usr/local/share/fonts/montage
  curl -fsSL -o /usr/local/share/fonts/montage/Alexandria.ttf \
    "https://raw.githubusercontent.com/google/fonts/main/ofl/alexandria/Alexandria%5Bwght%5D.ttf"
}
set -o pipefail
(system_tools || warn "system tools") &
(python_tools || warn "python tools") &
(npm i -g --silent hyperframes || warn hyperframes) &
(speech_model || warn "speech model") &
(cutout_model || warn "cutout model") &
(arabic_font || warn "arabic font") &
wait
fc-cache -f || true
echo "Montage tools ready"
exit 0
