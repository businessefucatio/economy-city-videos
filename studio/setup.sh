#!/bin/bash
# Run once per session: bash studio/setup.sh
set -e; H=$(cd "$(dirname "$0")" && pwd); cd "$H/engine"
python3 -c "import kokoro_onnx,pocketsphinx,skia,cv2,soundfile,scipy" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx pocketsphinx skia-python opencv-python-headless soundfile scipy numpy
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s kokoro.onnx ] || curl -sSL --retry 3 -o kokoro.onnx $U/kokoro-v1.0.onnx
[ -s voices.bin ] || curl -sSL --retry 3 -o voices.bin $U/voices-v1.0.bin
gcc -O3 -march=native -ffast-math -shared -fPIC eng.c -o eng.so -lm
which ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
